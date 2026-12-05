import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def fmt_num(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return "-\\dfrac{%d}{%d}" % (abs(val.numerator), val.denominator)
        return "\\dfrac{%d}{%d}" % (val.numerator, val.denominator)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ("%.6f" % val).rstrip("0").rstrip(".")
        return s.replace(".", ",")
    return str(val)

def fmt_dec(val):
    if isinstance(val, Fraction):
        val = float(val)
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return str(int(val))
    s = ("%.6f" % val).rstrip("0").rstrip(".")
    return s.replace(".", ",")

def fmt_signed_frac(val):
    if val >= 0:
        return "+ " + fmt_num(val)
    return "- " + fmt_num(abs(val))

def fmt_paren_neg(val):
    s = fmt_num(val)
    if val < 0:
        return "\\left(" + s + "\\right)"
    return s

def fmt_paren_dec(val):
    s = fmt_dec(val)
    if val < 0:
        return "\\left(" + s + "\\right)"
    return s

def bt_dang16_p2_b4_c1_ds7(self):
    # Dạng 16: Bài toán thực tế cân đĩa thăng bằng & quy tắc chuyển vế (có hình TikZ)
    w_left = Fraction(random.choice([25, 35, 45]), 10)
    w_one_right = Fraction(random.choice([375, 425, 475]), 100)
    w_right_total = 2 * w_one_right
    x_val = w_right_total - w_left

    s_wl = fmt_dec(w_left)
    s_wr1 = fmt_dec(w_one_right)
    s_wrt = fmt_dec(w_right_total)
    s_x = fmt_dec(x_val)

    tikz_scale = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "  \\coordinate (O) at (0,0);\n"
        "  \\coordinate (B1) at (-1.5,-1.5);\n"
        "  \\coordinate (B2) at (1.5,-1.5);\n"
        "  \\coordinate (T) at (0,1.2);\n"
        "  \\coordinate (L) at (-2.8,1.2);\n"
        "  \\coordinate (R) at (2.8,1.2);\n"
        "  \\draw[line width=1pt] (B1)--(B2)--(0.4,-1.2)--(-0.4,-1.2)--cycle;\n"
        "  \\draw[line width=1pt] (0,-1.2)--(T);\n"
        "  \\draw[line width=1pt] (L)--(R);\n"
        "  \\draw[line width=1pt] (-3.8,0.8)--(-1.8,0.8)--(-2.1,0.5)--(-3.5,0.5)--cycle;\n"
        "  \\draw[line width=1pt] (-2.8,1.2)--(-3.5,0.8) (-2.8,1.2)--(-2.1,0.8);\n"
        "  \\draw[line width=1pt] (1.8,0.8)--(3.8,0.8)--(3.5,0.5)--(2.1,0.5)--cycle;\n"
        "  \\draw[line width=1pt] (2.8,1.2)--(2.1,0.8) (2.8,1.2)--(3.5,0.8);\n"
        "  \\draw[line width=1pt] (-3.5,0.8) rectangle (-2.7,1.4) node[midway] {$%s$ kg};\n"
        "  \\draw[line width=1pt] (-2.6,0.8) rectangle (-1.9,1.3) node[midway] {$x$ kg};\n"
        "  \\draw[line width=1pt] (2.0,0.8) rectangle (2.75,1.4) node[midway] {$%s$ kg};\n"
        "  \\draw[line width=1pt] (2.85,0.8) rectangle (3.6,1.4) node[midway] {$%s$ kg};\n"
        "  \\fill (T) circle (1pt);\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (s_wl, s_wr1, s_wr1)
    )

    noidungcauhoi = (
        "Trên một chiếc cân đĩa đang ở trạng thái thăng bằng như hình vẽ bên dưới, đĩa bên trái đặt một quả cân nặng $%s\\text{ kg}$ và một túi gạo nặng $x\\text{ kg}$; đĩa bên phải đặt hai quả cân, mỗi quả nặng $%s\\text{ kg}$.%s Xét tính đúng sai của các khẳng định sau:"
        % (s_wl, s_wr1, tikz_scale)
    )

    loigiai_nb_1 = (
        "Đĩa bên phải có hai quả cân, mỗi quả nặng $%s\\text{ kg}$, nên tổng khối lượng ở đĩa bên phải là $%s + %s = %s\\text{ kg}$."
        % (s_wr1, s_wr1, s_wr1, s_wrt)
    )
    loigiai_th_1 = (
        "Vì cân ở trạng thái thăng bằng nên khối lượng hai đĩa bằng nhau, ta có đẳng thức $%s + x = %s$."
        % (s_wl, s_wrt)
    )
    loigiai_vd_1 = (
        "Áp dụng quy tắc chuyển vế, chuyển $%s$ từ vế trái sang vế phải và đổi dấu thành $-%s$, ta được $x = %s - %s$."
        % (s_wl, s_wl, s_wrt, s_wl)
    )
    loigiai_vdc_1 = (
        "Ta có $x = %s - %s = %s$. Vậy túi gạo nặng $%s\\text{ kg}$."
        % (s_wrt, s_wl, s_x, s_x)
    )

    while True:
        nb_da_1 = random.choice([
            "\\True Tổng khối lượng ở đĩa cân bên phải là $%s\\text{ kg}$" % s_wrt,
            "Tổng khối lượng ở đĩa cân bên phải là $%s\\text{ kg}$" % s_wr1
        ])
        th_da_1 = random.choice([
            "\\True Đẳng thức biểu diễn trạng thái thăng bằng của cân là $%s + x = %s$" % (s_wl, s_wrt),
            "Đẳng thức biểu diễn trạng thái thăng bằng của cân là $%s + x = %s$" % (s_wl, s_wr1)
        ])
        vd_da_1 = random.choice([
            "\\True Áp dụng quy tắc chuyển vế, khối lượng túi gạo được tính bởi $x = %s - %s$" % (s_wrt, s_wl),
            "Áp dụng quy tắc chuyển vế, khối lượng túi gạo được tính bởi $x = %s + %s$" % (s_wrt, s_wl)
        ])
        vdc_da_1 = random.choice([
            "\\True Túi gạo nặng $%s\\text{ kg}$" % s_x,
            "Túi gạo nặng $%s\\text{ kg}$" % fmt_dec(w_right_total + w_left)
        ])
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= sum("\\True" in ans for ans in answers) <= 3:
            break

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n"
        "\\choiceTFn \n"
        "{" + str(nb_da_1) + "}\n"
        "{" + str(th_da_1) + "}\n"
        "{" + str(vd_da_1) + "}\n"
        "{" + str(vdc_da_1) + "}\n"
        "\\loigiai{ \n"
        "\\begin{enumEX}[a)]{1} \n"
        "\\item " + str(loigiai_nb_1) + "\n"
        "\\item " + str(loigiai_th_1) + "\n"
        "\\item " + str(loigiai_vd_1) + "\n"
        "\\item " + str(loigiai_vdc_1) + "\n"
        "\\end{enumEX}} \n"
        "\\end{ex}\n \\end{minipage}\n\n"
    )
    return content
