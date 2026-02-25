from fastapi import APIRouter, Request, Response
from models.database.user import UserDetails
from models.schemas.login import LoginRequest, SignupRequest, SignupResponse, LoginResponse
from asgiref.sync import sync_to_async
from utils.auth_secrets import create_access_token

router = APIRouter(tags=["Authentication"])

@router.post('/signup', response_model=SignupResponse)
async def signup(
    request:Request,
    body:SignupRequest,
    response:Response
):
    try:
        exists = await sync_to_async(UserDetails.objects.filter(email = body.email).exists)()
        if exists:
            response.status_code =400
            return SignupResponse(
                status=False,
                message="Email Already Registered.",
                data={},
                status_code=response.status_code
            )
            
        user = UserDetails(
            email= body.email,
            mobile_number = body.mobile_number,
            name=body.name,
        )
        
        user.set_password(body.password)
        await sync_to_async(user.save)()
        
        response.status_code=201
        return SignupResponse(
            status=True,
            message="User Registered Successfully.",
            data={},
            status_code=response.status_code
        )
        
        
    except Exception as e:
        response.status_code = 500
        return SignupResponse (
            status=False,
            message=f"Error in signup: {str(e)}",
            data={},
            status_code=response.status_code
        )
    
    
    
    
@router.post('/login', response_model=LoginResponse)
async def loginFunction(
    response:Response,
    body:LoginRequest
):
    try:
        userData = await sync_to_async(
            UserDetails.objects.filter(email=body.email).first
        )()
        if not userData:
            response.status_code =400
            return LoginResponse(
                status=False,
                message="There is no User Registered with this email.",
                data={},
                status_code=response.status_code
            )
            
        if not userData.verify_password(body.password):
            response.status_code =400
            return LoginResponse(
                status=False,
                message="Invalid Credentials.",
                data={},
                status_code=response.status_code
            )
            
        access_token = create_access_token({
            "sub": str(userData.user)
        })
        
        response.status_code=200
        return LoginResponse (
            status=True,
            message="Logged in Successfully.",
            data={
                "user_id":userData.user,
                "mobile_number":userData.mobile_number,
                "access_token":access_token
            },
            status_code=response.status_code
        )
            
    except Exception as e:
        response.status_code = 500
        return LoginResponse (
            status=False,
            message=f"Error in Login: {str(e)}",
            data={},
            status_code=response.status_code
        )