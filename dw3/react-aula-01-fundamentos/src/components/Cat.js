
const Cat = (props) => {
    return(
        <>
            <div>
                <h3>Nome do gato: {props.nome}</h3>
                <p>Raça: {props.raca}</p>
                <p>Idade: {props.idade}</p>
                <p>Nome do dono: {props.nomeDono}</p>
            </div>
        </>
    )
}

export default Cat