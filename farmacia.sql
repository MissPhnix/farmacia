
create database farmacia;

create table medicamento(
 id serial primary key,
 nome varchar(50) not null,
 lote int not null,
 validade date not null,
 tipo varchar(30) not null,
 condicoes_armazenamento text not null
 estoque int not null
);

create table operacoes(
 id serial primary key,
 nome_responsavel varchar(60) not null,
 nome_cliente varchar(60) not null,
 data_op date not null,
 tipo boolean not null,
 medicamento_id int,
 foreign key (medicamento_id) references medicamento(id)
);

insert into medicamento(nome, lote, validade, tipo, condicoes_armazenamento) values ('ibuprofeno', 1, '23-12-2027', 'comprimido', 'em temperatura ambiente, longe da luz e umidade.', 100);
insert into operacoes(nome_responsavel, nome_cliente, data_op, tipo, medicamento_id) values ('Agatha Álvares', 'Ricardo Borges', '30-04-2026', true, 1);

