import { Label } from "../ui/label"
import { GoogleOAuthProvider, GoogleLogin } from "@react-oauth/google";
import { Separator } from "../ui/separator";
import { Input } from "../ui/input";
import { Button } from "../ui/button";

export function AuthPage() {
    return <div className="h-screen w-full flex justify-center items-center">
        <div className="h-screen w-full bg-[#F7F7F3] flex justify-center items-center ">
            <div className="h-130 w-100 shadow-2xl border-2 rounded-2xl py-4 px-2 flex flex-col gap-2">
                <Logo />
                <Label className="text-3xl text-[#252923]  font-semibold">Welcome back</Label>
                <span className="text-sm text-[#777D73]">Sign in to continue to your agent.</span>
                <GoogleButton />
                <div className="flex items-center gap-3">
                    <Separator className="flex-1" />
                    <span className="whitespace-nowrap text-xs text-[#777D73]">or sign in with email</span>
                    <Separator className="flex-1" />
                </div>
                <div>
                    <div className="flex flex-col gap-4 mt-3">
                        <div className=" flex flex-col gap-2">
                            <Label>Email</Label>
                            <Input placeholder="john@email.com" />
                        </div>
                        <div className=" flex flex-col gap-2">
                            <Label>password</Label>
                            <Input type="password" placeholder="********" />
                        </div>
                        <div className="flex justify-end text-sm hover:underline cursor-pointer">
                            <span>forget password?</span>
                        </div>
                        <Button className="text-lg h-10 bg-[#849B7A] hover:bg-[#62705c] cursor-pointer" >
                            Sign
                        </Button>
                    </div>
                    <div className="mt-3 text-xs text-center">
                        new to Nexa? <span className="text-sm hover:underline cursor-pointer">create an account</span>
                    </div>
                </div>
            </div>

        </div>
        <div className="h-screen w-full bg-[#EFEFE9]">

        </div>
    </div>
}

function Logo() {
    return <div className=" flex items-center gap-1 text-xl ">
        <span className=" px-1 rounded-sm font-semibold bg-[#849B7A]">N</span>
        <span className="font-semibold">Nexa</span>
    </div>
}


const googleClientId = "NEXT_PUBLIC_GOOGLE_CLIENT_ID!";
function GoogleButton() {
    return (
        <div className="w-full flex justify-center">
            <GoogleOAuthProvider clientId={googleClientId}>
                <GoogleLogin
                    theme="outline"
                    size="large"
                    shape="rectangular"
                    text="continue_with"
                    logo_alignment="center"
                    width="350"

                    onSuccess={async (cre) => {


                    }}
                    onError={() => console.log("Google login failed")}
                />
            </GoogleOAuthProvider>
        </div>
    );
}