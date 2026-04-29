create database if not exists bd_candidatos
character set utf8mb4
collate utf8mb4_unicode_ci;

use bd_candidatos;

create table candidatos(
    id int AUTO_INCREMENT primary key,
    nome varchar(100) not null,
    email varchar(100) not null unique,
    telefone varchar(15),
    vaga varchar(100) not null,
    ano_experiencia int default 0,
    data_cadastro timestamp default current_timestamp
);

-- insert de exemplo

insert into candidatos values ('Ana santos', 'anasantos@gmail.com','+244-929 202 743','DBA Mysql', 1),
('Julho santos', 'Julhosantos@gmail.com','+244-909 242 743','redes', 5),
('Mário silva', 'mariosilva@gmail.com','+244-922 202 983','TI','');