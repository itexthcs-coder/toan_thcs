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

def bt_dang20_p2_b4_c1_ds7(self):
    # Dạng 20: Độ cao tàu ngầm so với mực nước biển (kèm hình vẽ TikZ)
    h0 = Fraction(-random.choice([13, 17, 19]), 20)
    up_val = Fraction(random.choice([3, 4]), 10)
    down_val = Fraction(1, random.choice([4, 5]))

    h1 = h0 + up_val
    h2 = h1 - down_val

    s_h0_frac = fmt_num(h0)
    s_h0_dec = fmt_dec(h0)
    s_up = fmt_dec(up_val)
    s_down = fmt_num(down_val)
    s_h1_depth = fmt_dec(abs(h1))
    s_h2_dec = fmt_dec(h2)

    tikz_sub = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "  \\coordinate (L) at (-3.5,0);\n"
        "  \\coordinate (R) at (3.5,0);\n"
        "  \\coordinate (A) at (-1.5,-2.2);\n"
        "  \\coordinate (B) at (0,-1.0);\n"
        "  \\coordinate (C) at (1.8,-1.7);\n"
        "  \\draw[line width=1pt] (L)--(R) node[above left] {Mực nước biển ($0$ km)};\n"
        "  \\draw[line width=1pt, dashed] (-1.5,0)--(A);\n"
        "  \\draw[line width=1pt, dashed] (0,0)--(B);\n"
        "  \\draw[line width=1pt, dashed] (1.8,0)--(C);\n"
        "  \\draw[line width=1pt, ->] (A)--(B) node[midway, left] {$+%s$};\n"
        "  \\draw[line width=1pt, ->] (B)--(C) node[midway, right] {$-%s$};\n"
        "  \\fill (A) circle (1pt) node[below] {$A$ ($%s$)};\n"
        "  \\fill (B) circle (1pt) node[above right] {$B$};\n"
        "  \\fill (C) circle (1pt) node[below] {$C$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (s_up, s_down, s_h0_frac)
    )

    noidungcauhoi = (
        "Một tàu ngầm đang khảo sát đáy biển tại vị trí $A$ có độ cao $%s\\text{ km}$ so với mực nước biển. Tàu nổi lên theo phương thẳng đứng thêm $%s\\text{ km}$ tới độ sâu ngang vị trí $B$ để tránh rạn san hô, sau đó lại lặn xuống thêm $%s\\text{ km}$ tới vị trí $C$ để lấy mẫu vật.%s Xét tính đúng sai của các khẳng định sau:"
        % (s_h0_frac, s_up, s_down, tikz_sub)
    )

    loigiai_nb_1 = (
        "Đổi phân số ra số thập phân: $%s = %s$."
        % (s_h0_frac, s_h0_dec)
    )
    loigiai_th_1 = (
        "Tàu nổi lên tức là độ cao tăng thêm ($+%s$), sau đó lặn xuống tức là độ cao giảm đi ($-%s$), nên biểu thức tính độ cao cuối cùng là $%s + %s - %s$."
        % (s_up, s_down, s_h0_frac, s_up, s_down)
    )
    loigiai_vd_1 = (
        "Sau khi nổi lên tránh rạn san hô, độ cao của tàu ngầm là $%s + %s = %s\\text{ km}$, tức là ở độ sâu $%s\\text{ km}$ dưới mực nước biển."
        % (s_h0_dec, s_up, fmt_dec(h1), s_h1_depth)
    )
    loigiai_vdc_1 = (
        "Vị trí lấy mẫu vật cuối cùng của tàu ngầm ở độ cao $%s - %s = %s - %s = %s\\text{ km}$ so với mực nước biển."
        % (fmt_dec(h1), s_down, fmt_dec(h1), fmt_dec(down_val), s_h2_dec)
    )

    while True:
        nb_da_1 = random.choice([
            "\\True Độ cao ban đầu của tàu ngầm viết dưới dạng số thập phân là $%s\\text{ km}$" % s_h0_dec,
            "Độ cao ban đầu của tàu ngầm viết dưới dạng số thập phân là $%s\\text{ km}$" % fmt_dec(abs(h0))
        ])
        th_da_1 = random.choice([
            "\\True Biểu thức tính độ cao cuối cùng của tàu ngầm so với mực nước biển là $%s + %s - %s$" % (s_h0_frac, s_up, s_down),
            "Biểu thức tính độ cao cuối cùng của tàu ngầm so với mực nước biển là $%s - %s + %s$" % (s_h0_frac, s_up, s_down)
        ])
        vd_da_1 = random.choice([
            "\\True Sau khi nổi lên tránh rạn san hô, tàu ngầm ở độ sâu $%s\\text{ km}$ dưới mực nước biển" % s_h1_depth,
            "Sau khi nổi lên tránh rạn san hô, tàu ngầm ở độ sâu $%s\\text{ km}$ dưới mực nước biển" % fmt_dec(abs(h0 - up_val))
        ])
        vdc_da_1 = random.choice([
            "\\True Vị trí lấy mẫu vật cuối cùng của tàu ngầm ở độ cao $%s\\text{ km}$ so với mực nước biển" % s_h2_dec,
            "Vị trí lấy mẫu vật cuối cùng của tàu ngầm ở độ cao $%s\\text{ km}$ so với mực nước biển" % fmt_dec(h1 + down_val)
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
