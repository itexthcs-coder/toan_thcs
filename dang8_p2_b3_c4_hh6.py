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

def bt_dang8_p2_b3_c4_hh6(self):
    d1 = 2 * randint(4, 9)
    d2 = 2 * randint(3, 6)
    if d1 <= d2:
        d1 = d2 + 4
    nua_d2 = d2 // 2
    dt_thoi = (d1 * d2) // 2
    cv_hcn_ghep = 2 * (d1 + nua_d2)
    dt_hcn_ngoai = d1 * d2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (-1.6,0)--(0,0.9)--(1.6,0)--(0,-0.9)--cycle;\n'
        '\\draw[line width=1pt, dashed] (-1.6,0)--(1.6,0) (0,-0.9)--(0,0.9);\n'
        '\\draw[line width=1pt, ->] (2.1,0)--(2.9,0);\n'
        '\\draw[line width=1pt] (3.4,-0.45) rectangle (6.6,0.45);\n'
        '\\draw[line width=1pt] (3.4,-0.45)--(5.0,0.45)--(6.6,-0.45);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một hình thoi có hai đường chéo dài $%s\\text{ cm}$ và $%s\\text{ cm}$. '
        'Cắt hình thoi theo hai đường chéo rồi ghép các phần lại thành một hình chữ nhật (như hình vẽ). '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (d1, d2, tikz)
    )

    p1 = [
        ('\\True Hình chữ nhật ghép được có một cạnh bằng $%s\\text{ cm}$ và cạnh còn lại bằng $%s\\text{ cm}$' % (d1, nua_d2),
         'Đúng. Một cạnh của hình chữ nhật bằng đường chéo $%s\\text{ cm}$, cạnh kia bằng nửa đường chéo còn lại là $%s : 2 = %s\\text{ (cm)}$.' % (d1, d2, nua_d2)),
        ('Hình chữ nhật ghép được có kích thước là $%s\\text{ cm}$ và $%s\\text{ cm}$' % (d1, d2),
         'Sai. Cạnh còn lại của hình chữ nhật chỉ bằng một nửa đường chéo thứ hai, tức là $%s\\text{ cm}$.' % nua_d2),
    ]
    p2 = [
        ('\\True Diện tích của hình chữ nhật ghép được bằng $%s\\text{ cm}^2$' % dt_thoi,
         'Đúng. Diện tích hình chữ nhật là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$, đúng bằng diện tích hình thoi.' % (d1, nua_d2, dt_thoi)),
        ('Diện tích của hình chữ nhật ghép được bằng $%s\\text{ cm}^2$' % dt_hcn_ngoai,
         'Sai. Diện tích hình chữ nhật ghép được là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (d1, nua_d2, dt_thoi)),
    ]
    p3 = [
        ('\\True Chu vi của hình chữ nhật ghép được bằng $%s\\text{ cm}$' % cv_hcn_ghep,
         'Đúng. Chu vi hình chữ nhật ghép được là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (d1, nua_d2, cv_hcn_ghep)),
        ('Chu vi của hình chữ nhật ghép được bằng $%s\\text{ cm}$' % (2 * (d1 + d2)),
         'Sai. Chu vi hình chữ nhật ghép được là $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.' % (d1, nua_d2, cv_hcn_ghep)),
    ]
    p4 = [
        ('\\True Nếu vẽ một hình chữ nhật có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ thì diện tích của nó gấp đôi diện tích hình thoi' % (d1, d2),
         'Đúng. Hình chữ nhật $%s\\text{ cm} \\times %s\\text{ cm}$ có diện tích $%s\\text{ cm}^2 = 2 \\cdot %s\\text{ cm}^2$.' % (d1, d2, dt_hcn_ngoai, dt_thoi)),
        ('Nếu vẽ một hình chữ nhật có kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ thì diện tích của nó bằng diện tích hình thoi' % (d1, d2),
         'Sai. Diện tích hình chữ nhật $%s\\text{ cm} \\times %s\\text{ cm}$ là $%s\\text{ cm}^2$, gấp $2$ lần diện tích hình thoi.' % (d1, d2, dt_hcn_ngoai)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
