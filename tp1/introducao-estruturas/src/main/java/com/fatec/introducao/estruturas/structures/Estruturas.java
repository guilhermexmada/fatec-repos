/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.fatec.introducao.estruturas.structures;

/**
 *
 * @author fatec-dsm2
 */
public class Estruturas {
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
                nomeDiaSemana = "Terça";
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
        
        System.out.println("O dia da semana é igual a " + nomeDiaSemana);
        
        for(int i = 0; i<5; i++){
            System.out.println("Contagem: " + i);
        }
        
        String[] nomes = new String[3];
        nomes[0] = "Ana";
        nomes[1] = "Bruno";
        nomes[2] = "Carla";
        
        int[][] numeros = new int[2][2];
        numeros[0][0] = 1;
        numeros[0][0] = 2;
        numeros[0][0] = 3;
        numeros[0][0] = 4;
        
        System.out.println("Elemento da linha 1, coluna 2 = " + numeros[0][1]);
    }
}
