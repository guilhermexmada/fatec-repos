/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.revisao_yuri;

/**
 *
 * @author fatec-dsm2
 */
public class NotasAlunos {
    private double[] notas = new double[5];
    private double media;
    
    public void setNotas(double[] notas){
        if(notas.length == 5){
            this.notas = notas;
        }
        else{
            throw new IllegalArgumentException("Quantidade de notas invalida");
        }
    }
    
    public void mediaNotas(){
        media = (notas[0] + notas[1] + notas[2] + notas[3] + notas[4]) / 5;
        System.out.println("A media das notas é: " + media);
    }
}
