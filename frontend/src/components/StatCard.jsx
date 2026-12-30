function StatCard (props){

    return(
        <div className="stat-card">
            <h2 className="stat-label">{props.label}</h2>
            <p className="stat-value">{props.value}</p>
        </div>
    )

}
export default StatCard