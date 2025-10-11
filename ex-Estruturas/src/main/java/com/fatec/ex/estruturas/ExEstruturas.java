/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.fatec.ex.estruturas;
import java.util.Scanner;
/**
 *
 * guilherme shimada pereira
 */
public class ExEstruturas {

    public static void main(String[] args) {
        //ex1
        Scanner input = new Scanner(System.in);
        double media = 0;
        double[] valores = new double[3];
        for(int i = 0; i < 3; i++){
           System.out.println("Digite 1 valor possivel para o produto: ");
           valores[i] =  Double.parseDouble(input.nextLine());
           media += valores[i];
        }
        media = media/3;
        if(media > 500){
            System.out.println("O produto tem um preco medio caro");
        } else {
            System.out.println("O produto tem um preco medio barato");
        }
        
        //ex2
        media = 0;
        double[][] v
    }
}
