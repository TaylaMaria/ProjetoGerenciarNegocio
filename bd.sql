create database acougue;

use acougue;

create table venda(
id int primary key auto_increment,
descricao varchar(100) not null,
valor decimal(10,2) not null,
data TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

create table investimento (
id int primary key auto_increment,
descricao varchar(100) not null,
valor decimal(10,2) not null,
data TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

create table fiado (
id int primary key auto_increment,
descricao varchar(100) not null,
nome varchar(100) not null,
valor decimal(10,2) not null,
data TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);