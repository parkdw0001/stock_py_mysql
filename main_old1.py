# 크롤링한 데이터를 DB로 읽어오는 함수 getCompany()
# 주식 데이터를 가져오는 함수 getStock()


import pymysql
import pandas as pd
import yfinance as yf

from datetime import datetime, timedelta


# DB 접속(권한, 계정/PW) 시 예외 처리
# pymysql.connect(host=, user=,password=, db=)

mysql_conn=pymysql.connect(host='localhost', user='root', password='12341234', db='us_stock2')

    # 연결객체에 커서가 sql문을 실행
    # sql="SELECT symbol,company_name FROM nasdaq_company LIMIT 5;"
    # mysql_cur.execute(sql)

    # mysql_cur가 위 sql을 돌리면 그 결과까지 mysql_cur가 가지고 있음
    # mysql_cur에서 fetchall()를 하면 결과를 반환


def getCompany():
    # 커서 객체
    mysql_cur=mysql_conn.cursor()
    
    # 하루 기간
    today = datetime.today() + timedelta(days=1)
    
     # 예외가 발생할 수 있는 코드
    try:
        sql='''
        select symbol, company_name, ipo_year, last_crawel_date_stock 
        from us_stock.nasdaq_company 
        where is_delete is null;
        '''
        mysql_cur.execute(sql)
        results = mysql_cur.fetchall()
        # print(f'결과 : {results}')
        
        for row in results:
            # print(f'rows : {row}')    
            _symbol = row[0]
            _company_name = row[1]
            if row[2] is None or row[2] == 0:
                _ipo_year = '1970'
            else:
                _ipo_year = row[2]
            if row[3] is None:
                _last_crawel_date_stock = str(_ipo_year) + '-01-01'
            else:
                _last_crawel_date_stock = row[3]
            
            print (f'_symbol : {_symbol}')
            if "." in _symbol:
                print(_symbol)
            else:
                if "/" in _symbol:
                    print(_symbol)
                else:
                    getStock(_symbol, _last_crawel_date_stock, today.strftime("%Y-%m-%d"))   
        
    except Exception as e:
        print(f'에러 : {e}')
        mysql_conn.commit()
        mysql_conn.close()
        return {'error': str(e)}
    
    

    

def getStock(_symbol, _start_date, _end_date):
    mysql_cur = mysql_conn.cursor()
    mysql_cur.execute("delete from us_stock.stock where date >= %s and date <= %s and symbol = %s", (_start_date, _end_date, _symbol))
    mysql_conn.commit()
    
    try:
         #yf.download already returns a DataFrame.
         
        stock_price = yf.download(_symbol, start=_start_date, end=_end_date)
        # stock_price는 리턴타입은 데이터프레임
        # print(f'stock_price : {stock_price}')
        for index, row in stock_price.iterrows():
            _date = index.strftime("%Y-%m-%d")
            _open = str(row["Open"])
            _high = str(row["High"])
            _low = str(row["Low"])
            _close = str(row["Close"])            
            _volume = str(row["Volume"])
            mysql_cur.execute("insert into us_stock.stock (date, symbol, open, high, low, close, volume) VALUES (%s, %s, %s, %s, %s, %s, %s)", (_date, _symbol, _open, _high, _low, _close, _volume))
            # mysql_cur.execute("insert into us_stock.stock (date, symbol, open, high, low, close, volume) VALUES (%s, %s, %s, %s, %s, %s, %s)", (_date, _symbol, float(_open), float(_high), float(_low), float(_close), int(_volume)))
        mysql_conn.commit()
        mysql_cur.execute("update us_stock.nasdaq_company set open = %s, high = %s, low = %s, close = %s, volume = %s, last_crawel_date_stock = %s where symbol = %s", (_open, _high, _low, _close, _volume, _date, _symbol))
        # mysql_cur.execute("update us_stock.nasdaq_company set open = %s, high = %s, low = %s, close = %s, volume = %s, last_crawel_date_stock = %s where symbol = %s", (float(_open), float(_high), float(_low), float(_close), int(_volume), _date, _symbol))
        mysql_conn.commit()
        
    
    except Exception as e:
        print ("error : " + str(e))
        mysql_conn.commit()
        mysql_conn.close()
        
        return {'error': str(e)}



# DB 사용후 접속 끊어줘야함(DB 리소스라서) mysql_conn.close()




if __name__== '__main__':
    getCompany()