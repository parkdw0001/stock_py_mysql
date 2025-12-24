-- DB
--    us_stock

-- CREATE DATABASE us_stock;

-- 테이블
--  nasdaq_company , stock

--  adj_close 시간외 종가 시간외 종가 = 15:40 ~ 16:00 사이에 이루어진 시간외 단일가
--  매매의 마지막 체결 가격 (가장 늦은 체결 가격)



-- CREATE TABLE nasdaq_company(
-- symbol VARCHAR(255),
-- company_name VARCHAR(255),
-- country VARCHAR (255),
-- ipo_year INT,
-- sector VARCHAR(255),
-- industry VARCHAR(255),
-- last_crawel_date_stock DATETIME,
-- is_delete VARCHAR(5),
-- open DECIMAL(18,2),
-- high DECIMAL(18,2),
-- low DECIMAL(18,2),
-- close DECIMAL(18,2),
-- adj_close DECIMAL(18,2),
-- volume BIGINT
-- );


-- -- 주키 추가하는 sql 
-- ALTER TABLE nasdaq_company ADD PRIMARY KEY(symbol);

-- DESCRIBE nasdaq_company;


-- CREATE TABLE stock(
-- date DATETIME,
-- symbol VARCHAR(255),
-- open DECIMAL(18,2),
-- high DECIMAL(18,2),
-- low DECIMAL(18,2),
-- close DECIMAL(18,2),
-- adj_close DECIMAL(18,2),
-- volume BIGINT
-- );

-- -- 데이터 양이 많을 때 주로 인덱스를 만들 때
-- -- 복합 인덱스를 만드는 경우
-- -- 쿼리 패턴에 따라 각각 다른 방향으로 효율적으로 동작하기 때문입니다.
-- CREATE INDEX ix_stock_1 ON stock(date,symbol);
-- CREATE INDEX ix_stock_2 ON stock(symbol,date);


-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('TSLA', 'Tesla Inc. Common Stock', 2010, 'Capital Goods', 'K2');

-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('MSFT', 'Microsoft Corporation Common Stock', 1986, 'Technology', 'K2');

-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('AMZN', 'Amazon.com Inc. Common Stock', 1997, 'Consumer Services', 'K2');

-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('AAPL', 'Apple Inc. Common Stock', 1980, 'Technology', 'K2');

-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('INTC', 'Intel Corporation Common Stock', NULL, 'Technology', 'K2');

-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('NVDA', 'NVIDIA Corporation Common Stock', 1999, 'Technology', 'K2');

-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('AMD', 'Advanced Micro Devices Inc. Common Stock', NULL, 'Technology', 'K2');

-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('META', 'Meta Platforms, Inc.', 2012, 'Technology', 'K2');

-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('AMPG', 'AMPG, Inc.', 2012, '', 'K2');

-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('CAR', 'CAR, Inc.', 2012, '', 'K2');

-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('UAN', 'UAN, Inc.', 2012, '', 'K2');

-- insert into nasdaq_company (symbol, company_name, ipo_year, sector, industry) values ('BHR', 'BHR, Inc.', 2012, '', 'K2');


SELECT * FROM nasdaq_company;

SELECT count(*) FROM nasdaq_company;


-- 접속이 되면 그 데이터베이스에서 커서 객체가 접근해서
-- 데이터를 한 행씩 가져옴

SELECT symbol,company_name FROM nasdaq_company LIMIT 5;


select symbol, company_name, ipo_year, last_crawel_date_stock 
from us_stock.nasdaq_company 
where is_delete is null;

SELECT * FROM stock;

ALTER TABLE us_stock.stock
DROP COLUMN adj_close

