/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package POO;

/**
 *
 * @author fatec-dsm2
 */


/*public class Pessoa {
    //Atributos
    private String nome;
    int idade;
    String email;
    
    //Construtor
    public Pessoa(String nome){
        this.nome = nome;
    }
    
    public Pessoa(String nome, int idade){
        this.nome = nome;
        this.idade = idade;
    }
    
    public Pessoa(String nome, String email, int idade){
        this.nome = nome;
        this.idade = idade;
        this.email = email;
    }
    
    //Geters e Setters
    public String getNome(){
        return this.nome;
    }
    public void setNome(String novoNome){
        this.nome = novoNome;
    }
    
    //Métodos
    public void falar(){
        System.out.println("Olá, meu nome é " + this.nome + ", e tenho " + this.idade + " anos, e meu email é: " + email);
    }
}*/

public class Pessoa 
{
    //Atributos 
    private String nome;
    private String email;
    private int idade;
    
    //Construtor
    private Pessoa(Builder builder)
    {
        this.nome = builder.nome;
        this.email = builder.email;
        this.idade = builder.idade;
    }
    
    //Getters
    public String getNome()
    {
        return nome;
    }
    
    public String getEmail()
    {
        return email;
    }
    
    public int getIdade()
    {
        return idade;
    }
    
    //Pattern Builder
    public static class Builder
    {
        private String nome;
        private String email;
        private int idade;
        
        public Builder nome(String nome)
        {
            this.nome = nome;
            return this;
        }
        
        public Builder email(String email)
        {
            this.email = email;
            return this;
        }
        
        public Builder idade(int idade)
        {
            this.idade = idade;
            return this;
        }
        
        public Pessoa build()
        {
            return new Pessoa(this);
        }
    }
}
