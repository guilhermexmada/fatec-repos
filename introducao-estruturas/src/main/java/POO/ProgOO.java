/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package POO;

/**
 *
 * @author fatec-dsm2
 */
public class ProgOO {
    public static void main (String[] args){
        Pessoa.Builder pessoaBuilder = new Pessoa.Builder().email("asdsad").nome("Meu nome");
        
        pessoaBuilder.email("matheus@gmail");
        
        
        System.out.println("Meu nome é " + pessoaBuilder.build().getEmail());
        
    }
}
