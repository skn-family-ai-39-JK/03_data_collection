use menudb;

create table if not exists naver_news (
    id int primary key auto_increment,
    title varchar(512),
    originallink varchar(512),
    link varchar(512),
    description text,
    pub_date varchar(512),
    created_at datetime default (current_timestamp),
    constraint uq_naver_news_link unique (link)
);

-- 검색어별로 조회된 뉴스 기록
create table if not exists news_search (
    id int primary key auto_increment,
    keyword varchar(100) not null,
    news_id int not null,
    created_at datetime default (current_timestamp),
    constraint uq_news_search unique (keyword, news_id),
    constraint fk_news_search_news foreign key (news_id) references naver_news (id) on delete cascade
);
