use restaurante_db;

CREATE TABLE menu (
	id int auto_increment not null ,
    nombre varchar(50),
    PRIMARY KEY (id)
);

insert into menu(nombre) values ("comida");
select * from menu;