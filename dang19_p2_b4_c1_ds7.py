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

def bt_dang19_p2_b4_c1_ds7(self):
    # Dạng 19: Khoảng cách thiên văn và vận tốc ánh sáng (lũy thừa của 10)
    # 1,5 * 10^8 km -> 500s (8 phút 20 giây)
    mars_coef = random.choice([Fraction(228, 100), Fraction(216, 100), Fraction(240, 100)])
    t_earth = 500
    t_mars = int((mars_coef * 1000) // 3)
    t_diff = t_mars - t_earth
    diff_min = t_diff // 60
    diff_sec = t_diff % 60

    s_mars = fmt_dec(mars_coef)

    noidungcauhoi = (
        "Vận tốc ánh sáng trong chân không xấp xỉ $3 \\cdot 10^5\\text{ km/s}$. Khoảng cách trung bình từ Mặt Trời đến Trái Đất là $1,5 \\cdot 10^8\\text{ km}$, và từ Mặt Trời đến Sao Hỏa tại một thời điểm là $%s \\cdot 10^8\\text{ km}$. Xét tính đúng sai của các khẳng định sau:"
        % s_mars
    )

    loigiai_nb_1 = (
        "Tỉ số giữa khoảng cách từ Mặt Trời đến Trái Đất và quãng đường ánh sáng đi được trong $1$ giây là $\\dfrac{1,5 \\cdot 10^8}{3 \\cdot 10^5} = 0,5 \\cdot 10^3 = 500$ (lần)."
    )
    loigiai_th_1 = (
        "Thời gian ánh sáng từ Mặt Trời chiếu tới Trái Đất là $500$ giây $= 8$ phút $20$ giây."
    )
    loigiai_vd_1 = (
        "Thời gian ánh sáng đi từ Mặt Trời tới Sao Hỏa là $\\dfrac{%s \\cdot 10^8}{3 \\cdot 10^5} = %s \\cdot 10^3 = %d$ (giây)."
        % (s_mars, fmt_dec(mars_coef / 3), t_mars)
    )
    loigiai_vdc_1 = (
        "Khi Trái Đất và Sao Hỏa nằm cùng phía và thẳng hàng với Mặt Trời, thời gian ánh sáng phản xạ từ Sao Hỏa tới Trái Đất là $%d - 500 = %d$ giây $= %d$ phút $%d$ giây (ít hơn $5$ phút)."
        % (t_mars, t_diff, diff_min, diff_sec)
    )

    while True:
        nb_da_1 = random.choice([
            "\\True Khoảng cách từ Mặt Trời đến Trái Đất gấp $500$ lần quãng đường ánh sáng đi được trong $1$ giây",
            "Khoảng cách từ Mặt Trời đến Trái Đất gấp $50$ lần quãng đường ánh sáng đi được trong $1$ giây"
        ])
        th_da_1 = random.choice([
            "\\True Ánh sáng từ Mặt Trời chiếu tới Trái Đất mất khoảng $8$ phút $20$ giây",
            "Ánh sáng từ Mặt Trời chiếu tới Trái Đất mất khoảng $8$ phút $30$ giây"
        ])
        vd_da_1 = random.choice([
            "\\True Thời gian ánh sáng đi từ Mặt Trời tới Sao Hỏa là $%d$ giây" % t_mars,
            "Thời gian ánh sáng đi từ Mặt Trời tới Sao Hỏa là $%d$ giây" % (t_mars * 10)
        ])
        vdc_da_1 = random.choice([
            "\\True Khi Trái Đất và Sao Hỏa nằm cùng phía và thẳng hàng với Mặt Trời, ánh sáng từ Sao Hỏa tới Trái Đất mất ít hơn $5$ phút",
            "Khi Trái Đất và Sao Hỏa nằm cùng phía và thẳng hàng với Mặt Trời, ánh sáng từ Sao Hỏa tới Trái Đất mất hơn $5$ phút"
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
