/*
function Test(){
    let name=['lucky','pandu','sai','nanna'];
    return(
        <div>
           {
            name.map((n)=>{
                return <h2>hii {n}!!</h2>
            })
           }
        </div>
    );
}
export default Test;
*/
import StudentCard from "./StudentCard.jsx";
function Test(){
    let students=[
        {
            "name":"sai",
            "marks":56
        },
        {
            "name":"ravi",
            "marks":66
        },
        {
            "name":"teja",
            "marks":76
        },
        {
            "name":"jyothi",
            "marks":86
        },
        {
            "name":"prasad",
            "marks":96
        },
        {
            "name":"mani",
            "marks":47
        }
    ];
    return(
        <div>
            {
                students.map((std)=>{
                    return <StudentCard name={std.name} marks={std.marks}/>;
                })
            }
        </div>
    );
}
export default Test;