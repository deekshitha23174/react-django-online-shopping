import '../css/StudentCard.css';
function StudentCard(props){
    return(
        <div className='studentcard'>
            <p>
                <strong>Name:</strong>
                {props.name}
            </p>
            <p>
                <strong>Marks:</strong>
                {props.marks}
            </p>

        </div>
    );
}
export default StudentCard;