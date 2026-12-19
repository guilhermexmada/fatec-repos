// expressões javascript
// como imprimir variáveis JS dentro do HTML

const User = () => {
    // variáveis devem ser criadas dentro da função
    const name = 'Guilherme Shimada Pereira'

    return (
        <>
            <div>Bem-vindo, {name}!</div>
        </>
    )
}

export default User