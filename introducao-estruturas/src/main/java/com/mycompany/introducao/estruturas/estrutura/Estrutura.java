/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.introducao.estruturas.estrutura;

/**
 *
 * @author fatec-dsm2
 */
public class Estrutura {
    public static void main(String[] args){
        int idade = 18;
        
        if(idade >= 18)
        {
            System.out.println("Voce e maior de idade");
        }
        else 
        {
            System.out.println("Voce e menor de idade");
        }
        
        int diaSemana = 3;
        String nomeDiaSemana;
        
        switch (diaSemana) {
            case 1:
                nomeDiaSemana = "Domingo";
                break;
            case 2:
                nomeDiaSemana = "Segunda";
                break;
            case 3:
                nomeDiaSemana = "Terca";
                break;
            case 4:
                nomeDiaSemana = "Quarta";
                break;
            case 5:
                nomeDiaSemana = "Quinta";
                break;
            case 6:
                nomeDiaSemana = "Sexta";
                break;
            case 7:
                nomeDiaSemana = "Sabado";
                break;
            default:
                throw new AssertionError();
        }
        
        System.out.println("O dia da semana e igual a " + nomeDiaSemana);
        
        for(int i = 0; i < 5; i++)
        {
            System.out.println("Contador: " + i);
        }
        
        String[] nomes = new String[3];
        
        nomes[0] = "Ana";
        nomes[1] = "Bruno";
        nomes[2] = "Carla";
        
        System.out.println("A segunda posicao do array e " + nomes[2]);
        
        int[][] numeros = new int[2][2];
        
        numeros[0][0] = 1;
        numeros[0][1] = 3;
        numeros[0][1] = 6;
        
        System.out.println("Elemento na posicao 3 na linha 1 e " + numeros[0][1]);
        
    } 
}
