export default {
  fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === "www.onshell.ai") {
      url.hostname = "onshell.ai";
      url.protocol = "https:";
      url.port = "";
      return Response.redirect(url.href, 301);
    }
    return env.ASSETS.fetch(request);
  },
};
