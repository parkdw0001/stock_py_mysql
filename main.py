# 수정된 전체 코드 (adj_close 컬럼 삭제 후 실행 가능)
# 주요 수정 포인트:
# 1. yf.download()에 tickers=_symbol, progress=False, threads=False 추가
# 2. DataFrame이 비어있는지 확인
# 3. float()으로 명시적 변환 (DECIMAL(18,2)와 호환)
# 4. 마지막 행(최신 데이터)으로 nasdaq_company 업데이트
# 5. 에러 발생 시 rollback() 추가
# 6. 특수 심볼 (.) 포함 시 스킵 (필요 시 유지 가능)

from datetime import datetime, timedelta
import pymysql
import pandas as pd
import yfinance as yf

# DB 연결
mysql_conn = pymysql.connect(
    host='localhost',
    user='root',
    password='12341234',
    db='us_stock2'
)

def getCompany():
    mysql_cur = mysql_conn.cursor()
    today = datetime.today() + timedelta(days=1)  # 내일까지 데이터 가져오기

    try:
        mysql_cur.execute("""
            SELECT symbol, company_name, ipo_year, last_crawel_date_stock 
            FROM us_stock.nasdaq_company 
            WHERE is_delete IS NULL;
        """)
        results = mysql_cur.fetchall()

        print(f"총 {len(results)}개 종목 처리 시작")

        for row in results:
            _symbol = row[0].strip()  # 혹시 공백 제거
            _company_name = row[1]

            # IPO 연도 처리
            _ipo_year = '1970' if row[2] is None or row[2] == 0 else str(row[2])

            # 마지막 크롤링 날짜
            _start_date = row[3] if row[3] else f"{_ipo_year}-01-01"

            print(f"처리 중: {_symbol} ({_company_name})")

            # 특수 심볼은 스킵 (필요 시 주석 처리)
            if "." in _symbol or "/" in _symbol:
                print(f"  → 특수 심볼로 스킵: {_symbol}")
                continue

            getStock(_symbol, _start_date, today.strftime("%Y-%m-%d"))

        print("모든 종목 처리 완료")

    except Exception as e:
        print(f"getCompany 에러: {e}")
        mysql_conn.rollback()
        mysql_conn.close()
        return {'error': str(e)}

    finally:
        mysql_conn.close()  # 항상 연결 닫기


def getStock(_symbol, _start_date, _end_date):
    mysql_cur = mysql_conn.cursor()

    try:
        # 기존 데이터 삭제
        mysql_cur.execute("""
            DELETE FROM us_stock2.stock 
            WHERE date >= %s AND date <= %s AND symbol = %s
        """, (_start_date, _end_date, _symbol))
        mysql_conn.commit()

        # yfinance 데이터 가져오기 (중요: progress=False, threads=False)
        stock_price = yf.download(
            tickers=_symbol,
            start=_start_date,
            end=_end_date,
            progress=False,
            threads=False,
            auto_adjust=False
        )

        if stock_price.empty:
            print(f"  → 데이터 없음: {_symbol} ({_start_date} ~ {_end_date})")
            return

        print(f"  → {len(stock_price)}개 데이터 가져옴: {_symbol}")

        # 일별 데이터 insert
        inserted_count = 0
        for date, row in stock_price.iterrows():
            _date = date.strftime("%Y-%m-%d")

            mysql_cur.execute("""
                INSERT INTO us_stock2.stock 
                (date, symbol, open, high, low, close, volume)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                _date,
                _symbol,
                float(row["Open"]),
                float(row["High"]),
                float(row["Low"]),
                float(row["Close"]),
                int(row["Volume"])
            ))
            inserted_count += 1

        mysql_conn.commit()
        print(f"  → {inserted_count}개 행 삽입 완료")

        # nasdaq_company 테이블의 최신 값 업데이트 (마지막 행 사용)
        if not stock_price.empty:
            last_row = stock_price.iloc[-1]  # 가장 최근 날짜
            last_date = stock_price.index[-1].strftime("%Y-%m-%d")

            mysql_cur.execute("""
                UPDATE us_stock2.nasdaq_company 
                SET 
                    open = %s, high = %s, low = %s, close = %s,
                    volume = %s, last_crawel_date_stock = %s
                WHERE symbol = %s
            """, (
                float(last_row["Open"]),
                float(last_row["High"]),
                float(last_row["Low"]),
                float(last_row["Close"]),
                int(last_row["Volume"]),
                last_date,
                _symbol
            ))
            mysql_conn.commit()
            print(f"  → nasdaq_company 최신 값 업데이트: {last_date}")

    except Exception as e:
        print(f"getStock({_symbol}) 에러: {e}")
        mysql_conn.rollback()

    finally:
        mysql_cur.close()


if __name__ == '__main__':
    getCompany()