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


def fmt_dec(val):
    if isinstance(val, Fraction):
        d = (Decimal(val.numerator) / Decimal(val.denominator)).normalize()
    elif isinstance(val, Decimal):
        d = val.normalize()
    else:
        return str(val)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_tf_question(noidungcauhoi, pairs):
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        chosen = [random.choice(p) for p in pairs]
        answers = [c[0] for c in chosen]
        if 1 <= count_true_answers(answers) <= 3:
            break

    random.shuffle(chosen)
    shuffled_answers = [c[0] for c in chosen]
    shuffled_solutions = [c[1] for c in chosen]

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

def bt_dang11_p2_b3_c4_hh6(self):
    # Hình chữ nhật có chiều dài gấp 4 lần chiều rộng -> cạnh hình vuông cùng diện tích là 2*r (số nguyên đẹp)
    # hoặc gấp 9 lần -> 3*r
    k = random.choice([2, 3])
    r = randint(2, 6)
    d = (k * k) * r
    c_hv = k * r
    s = d * r
    cv_hcn = 2 * (d + r)
    cv_hv = 4 * c_hv

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.6,0.9);\n'
        '\\node[below] at (1.8,0) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,0.45) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (d, r)
    )

    noidungcauhoi = (
        'Cho một hình chữ nhật có chiều rộng là $%s\\text{ cm}$ và chiều dài gấp $%s$ lần chiều rộng (như hình vẽ). '
        'Người ta cắt và ghép lại thành một hình vuông có diện tích bằng diện tích hình chữ nhật đó. '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (r, k * k, tikz)
    )

    p1 = [
        ('\\True Chu vi của hình chữ nhật ban đầu bằng $%s\\text{ cm}$' % cv_hcn,
         'Đúng. Chiều dài là $%s \\cdot %s = %s\\text{ (cm)}$, chu vi hình chữ nhật là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (k * k, r, d, d, r, cv_hcn)),
        ('Chu vi của hình chữ nhật ban đầu bằng $%s\\text{ cm}$' % (d + r),
         'Sai. Chu vi hình chữ nhật là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (d, r, cv_hcn)),
    ]
    p2 = [
        ('\\True Diện tích của hình chữ nhật ban đầu bằng $%s\\text{ cm}^2$' % s,
         'Đúng. Diện tích hình chữ nhật là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (d, r, s)),
        ('Diện tích của hình chữ nhật ban đầu bằng $%s\\text{ cm}^2$' % (s + r),
         'Sai. Diện tích hình chữ nhật là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (d, r, s)),
    ]
    p3 = [
        ('\\True Độ dài cạnh của hình vuông ghép được bằng $%s\\text{ cm}$' % c_hv,
         'Đúng. Hình vuông có diện tích $%s\\text{ cm}^2 = %s \\cdot %s\\text{ (cm}^2\\text{)}$, nên cạnh hình vuông bằng $%s\\text{ cm}$.' % (s, c_hv, c_hv, c_hv)),
        ('Độ dài cạnh của hình vuông ghép được bằng $%s\\text{ cm}$' % (s // 4),
         'Sai. Không chia diện tích cho $4$; vì $%s = %s^2$ nên cạnh hình vuông là $%s\\text{ cm}$.' % (s, c_hv, c_hv)),
    ]
    p4 = [
        ('\\True Chu vi hình chữ nhật ban đầu lớn hơn chu vi hình vuông ghép được là $%s\\text{ cm}$' % (cv_hcn - cv_hv),
         'Đúng. Chu vi hình vuông là $4 \\cdot %s = %s\\text{ (cm)}$, nhỏ hơn chu vi hình chữ nhật là $%s - %s = %s\\text{ (cm)}$.' % (c_hv, cv_hv, cv_hcn, cv_hv, cv_hcn - cv_hv)),
        ('Chu vi của hình vuông ghép được bằng chu vi hình chữ nhật ban đầu',
         'Sai. Chu vi hình vuông là $%s\\text{ cm}$, khác chu vi hình chữ nhật là $%s\\text{ cm}$.' % (cv_hv, cv_hcn)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
