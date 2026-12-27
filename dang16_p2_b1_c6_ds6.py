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

def bt_dang16_p2_b1_c6_ds6(self):
    # Dạng 16: Bài toán thực tế vòi nước chảy vào bể (phân số tối giản lượng nước và phần trống, TikZ)
    T_full = random.choice([36, 40, 45, 48, 60])
    t1 = random.choice([10, 12, 15, 18, 20])
    t2 = random.choice([24, 25, 27, 30])
    while t1 >= T_full or t2 >= T_full or t1 == t2:
        t1 = 12
        t2 = 24
    f1 = Fraction(t1, T_full)
    f_empty1 = Fraction(T_full - t1, T_full)
    f2 = Fraction(t2, T_full)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\fill[black!15] (0,0) rectangle (3.8,0.9);\n'
        '\\draw[line width=1.1pt] (0,2.2)--(0,0)--(3.8,0)--(3.8,2.2);\n'
        '\\draw[line width=0.8pt, dashed] (0,0.9)--(3.8,0.9);\n'
        '\\draw[line width=1pt] (0.2,2.7)--(0.7,2.7)--(0.7,2.4);\n'
        '\\draw[line width=0.8pt, dashed] (0.7,2.3)--(0.7,1.0);\n'
        '\\node at (2.1,0.45) {Nước đã chảy};\n'
        '\\node at (2.1,1.55) {Phần bể trống};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một vòi nước chảy đều vào một bể không có nước, sau $%s$ phút thì đầy bể. Xét tính đúng, sai của các khẳng định sau:\n%s' % (T_full, tikz))

    l1 = [
        ('\\True Mỗi phút vòi nước chảy được $\\dfrac{1}{%s}$ bể' % (T_full),
         'Đúng. Vì sau $%s$ phút vòi chảy đầy $1$ bể nên mỗi phút vòi chảy được $\\dfrac{1}{%s}$ bể.' % (T_full, T_full)),
        ('Mỗi phút vòi nước chảy được $\\dfrac{%s}{60}$ bể' % (T_full),
         'Sai. Sau $%s$ phút mới đầy bể nên mỗi phút lượng nước chảy vào chiếm $\\dfrac{1}{%s}$ bể.' % (T_full, T_full))
    ]
    l2 = [
        ('\\True Sau $%s$ phút, lượng nước đã chảy chiếm $\\dfrac{%s}{%s}$ bể (dạng phân số tối giản)' % (t1, f1.numerator, f1.denominator),
         'Đúng. Sau $%s$ phút lượng nước đã chảy chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ bể (chia cả tử và mẫu cho $%s$).' % (t1, t1, T_full, f1.numerator, f1.denominator, math.gcd(t1, T_full))),
        ('Sau $%s$ phút, lượng nước đã chảy chiếm $\\dfrac{%s}{%s}$ bể' % (t1, f1.denominator, f1.numerator),
         'Sai. Phân số đúng biểu thị lượng nước sau $%s$ phút là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ bể.' % (t1, t1, T_full, f1.numerator, f1.denominator))
    ]
    l3 = [
        ('\\True Sau $%s$ phút, phần bể còn trống chưa có nước chiếm $\\dfrac{%s}{%s}$ bể' % (t1, f_empty1.numerator, f_empty1.denominator),
         'Đúng. Phần bể chưa có nước ứng với thời gian chảy còn thiếu $%s - %s = %s$ phút, chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ bể.' % (T_full, t1, T_full - t1, T_full - t1, T_full, f_empty1.numerator, f_empty1.denominator)),
        ('Sau $%s$ phút, phần bể còn trống chiếm $\\dfrac{%s}{%s}$ bể' % (t1, f1.numerator, f1.denominator),
         'Sai. $\\dfrac{%s}{%s}$ là phần bể đã có nước, còn phần bể trống chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ bể.' % (f1.numerator, f1.denominator, T_full - t1, T_full, f_empty1.numerator, f_empty1.denominator))
    ]
    l4 = [
        ('\\True Sau $%s$ phút, lượng nước chảy được chiếm $\\dfrac{%s}{%s}$ bể' % (t2, f2.numerator, f2.denominator),
         'Đúng. Sau $%s$ phút lượng nước chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ bể.' % (t2, t2, T_full, f2.numerator, f2.denominator)),
        ('Nếu mở vòi chảy trong $%s$ phút thì lượng nước chảy vào bằng một nửa bể' % (T_full // 3),
         'Sai. Thời gian $%s$ phút bằng $\\dfrac{1}{3}$ của $%s$ phút, nên chỉ chảy được $\\dfrac{1}{3}$ bể (muốn được một nửa bể cần $%s$ phút).' % (T_full // 3, T_full, T_full // 2))
    ]

    while True:
        a1o, lg1 = random.choice(l1)
        a2o, lg2 = random.choice(l2)
        a3o, lg3 = random.choice(l3)
        a4o, lg4 = random.choice(l4)
        ds = [(a1o, lg1), (a2o, lg2), (a3o, lg3), (a4o, lg4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True')) <= 3:
            break

    random.shuffle(ds)
    sa = [o for o, _ in ds]
    ss = [lg for _, lg in ds]

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
