import '../css/ProductCard.css';

function ProductCard(props) {

    let imageUrl = "";

    if (props.ppicture) {
        imageUrl = props.ppicture.startsWith('http')
            ? props.ppicture
            : `http://127.0.0.1:8000${props.ppicture}`;
    }

    return (
        <div className='productcard'>

            {imageUrl && 
                <img 
                    src={imageUrl}
                    alt={props.proname}
                />
            }

            <p><strong>Product Name:</strong> {props.proname}</p>

            <p><strong>Product Price:</strong> {props.pprice}</p>

        </div>
    );
}

export default ProductCard;