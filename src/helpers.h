#pragma once
#include <filesystem>
#include <functional>

// generic interface for logging an error
using ErrorLogger = std::function<void(std::string lineContent,
                                       std::string errorMessage, int lineNum)>;

bool getHVSCpath(std::filesystem::path &outPath,
                 const std::filesystem::path &srcPath, const int debug = 0);

bool makeHVSCdir(ErrorLogger err, int line, std::filesystem::path hvscPath);

bool fileCopy(ErrorLogger err, int line, std::filesystem::path inFileName,
              std::filesystem::path outFileName);

std::string to_lower(std::string s);

inline std::string path_for_display(std::filesystem::path p) {
#ifdef _WIN32
    p.make_preferred();
#endif
    return p.string();
}

#if defined(_MSC_VER) && defined(DEBUG)
#define DEBUGGER __debugbreak()
#elif defined(__CLANG__) && defined(DEBUG)
#define DEBUGGER __builtin_debugtrap()
#elif defined(__GNUC__) && defined(DEBUG)
#define DEBUGGER __builtin_trap()
#else
#define DEBUGGER /* no op */
#endif
