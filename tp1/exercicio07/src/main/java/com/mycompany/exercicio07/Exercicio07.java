/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.exercicio07;
import java.util.Scanner;

/**
 *
 * @author fatec-dsm2
 */

public class Exercicio07 {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        
        double[] valorProduto = new double[3];
        double media;
        
        
        for(int i = 0; i < 3; i++)
        {
            System.out.println("Digite o valor do " + (i+1) + "° produto");
            valorProduto[i] = Double.parseDouble(input.nextLine());
        }
        
        media = (valorProduto[0] + valorProduto[1] +valorProduto[2])/3;
        
        if(media > 500)
        {
            System.out.println("Ta caro");
        }
        else
        {
            System.out.println("Ta barato");
        }
    }
}