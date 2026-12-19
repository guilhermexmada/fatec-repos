import styles from "@/components/Semaforo/Semaforo.module.css"

const Semaforo = () => {
    return(
        <>
            {/* Container */}
            {/* CSS Inline */}
            <div style={
                {
                    height: "100vh",
                    display: "flex",
                    flexDirection: "column",
                    alignItems: "center",
                    backgroundColor: "#f0f0f0",
                    marginTop: "30px",
                    color: "#000000"
                }
            }>
                <h3>Semáforo em React</h3>
                <br />
                {/* Luzes do Semáforo */}
                <div className={styles.luz}>

                </div>
            </div>
        </>
    )
}

export default Semaforo