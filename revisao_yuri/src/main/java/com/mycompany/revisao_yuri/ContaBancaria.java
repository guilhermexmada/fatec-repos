/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.revisao_yuri;

/**
 *
 * @author fatec-dsm2
 */
public class ContaBancaria {
    private int numeroConta;
    private double saldo = 0;
    
    public ContaBancaria(int numeroConta){
        this.numeroConta = numeroConta;
    }
    
    public void depositar(double value){
        this.saldo += value;
    }
    
    public void sacar(double value){
        if(saldo >= value){
            this.saldo -= value;
        }
    }
    
    public void getSaldo(){
        System.out.println("Saldo atual: " + this.saldo);
    }
}
