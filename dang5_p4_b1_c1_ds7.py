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

def bt_dang5_p4_b1_c1_ds7(self):
    # Dạng 5: Xác định tọa độ điểm nằm chính giữa hai điểm trên trục số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        mau = random.choice([3, 5, 7])
        tu_m = -random.choice([2, 3, 4])
        tu_n = tu_m + 2 * random.choice([2, 3, 4])
        if tu_n <= 0:
            tu_n = abs(tu_m) + 2
            
        fr_m = Fraction(tu_m, mau)
        fr_n = Fraction(tu_n, mau)
        fr_i = (fr_m + fr_n) / 2
        
        def fmt_fr(f):
            if f.denominator == 1:
                return str(f.numerator)
            if f.numerator < 0:
                return "-\\dfrac{%s}{%s}" % (abs(f.numerator), f.denominator)
            return "\\dfrac{%s}{%s}" % (f.numerator, f.denominator)
            
        str_m = fmt_fr(fr_m)
        str_n = fmt_fr(fr_n)
        str_i = fmt_fr(fr_i)
        
        kc_mn = fr_n - fr_m
        str_mn = fmt_fr(kc_mn)
        nua_mn = kc_mn / 2
        str_nua = fmt_fr(nua_mn)
        
        xm = round(float(fr_m) * 2.2, 2)
        xn = round(float(fr_n) * 2.2, 2)
        xi = round(float(fr_i) * 2.2, 2)
        
        noidungcauhoi = ("""Trên trục số, điểm $M$ biểu diễn số hữu tỉ $%s$ và điểm $N$ biểu diễn số hữu tỉ $%s$. Gọi $I$ là điểm nằm chính giữa đoạn thẳng $MN$ (cách đều $M$ và $N$). Hỏi điểm $I$ biểu diễn số hữu tỉ nào?"""
                         % (str_m, str_n))
        
        loigiai = ("""Vì $%s < 0 < %s$ nên trên trục số nằm ngang, điểm $M$ nằm trước gốc $O$, điểm $N$ nằm sau gốc $O$.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt, ->] (%s,0) -- (%s,0);
\\coordinate (O) at (0,0);
\\coordinate (M) at (%s,0);
\\coordinate (N) at (%s,0);
\\coordinate (I) at (%s,0);
\\fill (O) circle (1pt) node[below] {$0$};
\\fill (M) circle (1pt) node[above] {$M$} node[below=4pt] {$%s$};
\\fill (N) circle (1pt) node[above] {$N$} node[below=4pt] {$%s$};
\\fill (I) circle (1pt) node[above] {$I$};
\\end{tikzpicture}
\\end{center}
Độ dài đoạn thẳng $MN$ tính theo đơn vị trên trục số là:\\\\
$MN = MO + ON = \\left|%s\\right| + %s = %s$ (đơn vị).\\\\
Vì $I$ là điểm nằm chính giữa đoạn thẳng $MN$ nên khoảng cách từ $I$ đến $M$ và $N$ là:\\\\
$MI = IN = \\dfrac{MN}{2} = %s : 2 = %s$ (đơn vị).\\\\
Do điểm $I$ nằm bên trái điểm $N$ một khoảng bằng $%s$ đơn vị nên số hữu tỉ mà điểm $I$ biểu diễn là:\\\\
$%s - %s = %s$."""
                   % (str_m, str_n,
                      round(xm - 1.0, 2), round(xn + 1.0, 2), xm, xn, xi,
                      str_m, str_n,
                      str_m, str_n, str_mn,
                      str_mn, str_nua,
                      str_nua, str_n, str_nua, str_i))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
