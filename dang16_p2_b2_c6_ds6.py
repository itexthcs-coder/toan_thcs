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

def bt_dang16_p2_b2_c6_ds6(self):
    # Dạng 16: Bài toán thực tế so sánh phần bánh còn lại của hai bạn (TikZ hai hình tròn chia phần)
    cfgs = [
        ((3, 4), (5, 6), 12),
        ((3, 5), (7, 10), 10),
        ((5, 6), (7, 8), 24),
        ((5, 8), (7, 12), 24),
        ((5, 9), (5, 6), 18)
    ]
    (a1, b1), (a2, b2), mc = random.choice(cfgs)
    f1 = Fraction(a1, b1)
    f2 = Fraction(a2, b2)
    t1_mc = a1 * (mc // b1)
    t2_mc = a2 * (mc // b2)
    more_name = 'Tròn' if f2 > f1 else 'Vuông'
    less_name = 'Vuông' if f2 > f1 else 'Tròn'
    sym12 = '<' if f1 < f2 else '>'

    # Ve 2 banh tron co dinh voi b1 va b2 mieng
    s_ang1 = 360.0 / b1
    s_ang2 = 360.0 / b2
    slices1 = '\n'.join(['\\fill[black!18] (0,0)--(%s:1.15) arc (%s:%s:1.15)--cycle;' % (i * s_ang1, i * s_ang1, (i + 1) * s_ang1) for i in range(a1)])
    lines1 = '\n'.join(['\\draw[line width=0.8pt] (0,0)--(%s:1.15);' % (i * s_ang1) for i in range(b1)])
    slices2 = '\n'.join(['\\fill[black!18] (0,0)--(%s:1.15) arc (%s:%s:1.15)--cycle;' % (i * s_ang2, i * s_ang2, (i + 1) * s_ang2) for i in range(a2)])
    lines2 = '\n'.join(['\\draw[line width=0.8pt] (0,0)--(%s:1.15);' % (i * s_ang2) for i in range(b2)])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\begin{scope}[shift={(-3.1,0)}]\n'
        '%s\n\\draw[line width=1pt] (0,0) circle (1.15cm);\n%s\n'
        '\\node at (0,-1.55) {Phần bánh của Vuông ($\\dfrac{%s}{%s}$)};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(3.1,0)}]\n'
        '%s\n\\draw[line width=1pt] (0,0) circle (1.15cm);\n%s\n'
        '\\node at (0,-1.55) {Phần bánh của Tròn ($\\dfrac{%s}{%s}$)};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (slices1, lines1, a1, b1, slices2, lines2, a2, b2)
    )

    noidungcauhoi = ('Hai bạn Vuông và Tròn có hai chiếc bánh pizza giống hệt nhau. Bạn Vuông còn $\\dfrac{%s}{%s}$ cái bánh, bạn Tròn còn $\\dfrac{%s}{%s}$ cái bánh (phần tô màu trong hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s' % (a1, b1, a2, b2, tikz))

    l1 = [
        ('\\True Mẫu số chung nhỏ nhất của hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ là $%s$' % (a1, b1, a2, b2, mc),
         'Đúng. $\\text{BCNN}(%s, %s) = %s$.' % (b1, b2, mc)),
        ('Mẫu số chung nhỏ nhất của hai phân số là $%s$' % (b1 * b2),
         'Sai. $%s$ là tích hai mẫu nhưng chưa nhỏ nhất; $\\text{BCNN}(%s, %s) = %s$.' % (b1 * b2, b1, b2, mc))
    ]
    l2 = [
        ('\\True Khi quy đồng về mẫu chung $%s$, phần bánh còn lại của Vuông là $\\dfrac{%s}{%s}$ và của Tròn là $\\dfrac{%s}{%s}$' % (mc, t1_mc, mc, t2_mc, mc),
         'Đúng. Ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (a1, b1, t1_mc, mc, a2, b2, t2_mc, mc)),
        ('Khi quy đồng về mẫu chung $%s$, phần bánh còn lại của Tròn ít hơn của Vuông' % (mc) if f2 > f1 else 'Khi quy đồng về mẫu chung $%s$, phần bánh của hai bạn bằng nhau' % (mc),
         'Sai. Vì $%s %s %s$ nên $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$.' % (t1_mc, sym12, t2_mc, a1, b1, sym12, a2, b2))
    ]
    l3 = [
        ('\\True Phần bánh còn lại của bạn %s nhiều hơn phần bánh còn lại của bạn %s' % (more_name, less_name),
         'Đúng. Vì $\\dfrac{%s}{%s} %s \\dfrac{%s}{%s}$ nên bạn %s còn nhiều bánh hơn bạn %s.' % (a1, b1, sym12, a2, b2, more_name, less_name)),
        ('Phần bánh còn lại của bạn %s nhiều hơn bạn %s' % (less_name, more_name),
         'Sai. Quy đồng về cùng mẫu $%s$ cho thấy bạn %s còn nhiều bánh hơn.' % (mc, more_name))
    ]
    eaten1 = Fraction(b1 - a1, b1)
    eaten2 = Fraction(b2 - a2, b2)
    l4 = [
        ('\\True Phần bánh bạn Vuông đã ăn nhiều hơn phần bánh bạn Tròn đã ăn' if eaten1 > eaten2 else '\\True Phần bánh bạn Tròn đã ăn nhiều hơn phần bánh bạn Vuông đã ăn',
         'Đúng. Bạn Vuông đã ăn $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ cái bánh và bạn Tròn đã ăn $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ cái bánh.' % (b1 - a1, b1, mc - t1_mc, mc, b2 - a2, b2, mc - t2_mc, mc)),
        ('Tổng phần bánh còn lại của cả hai bạn bằng đúng $1$ cái bánh',
         'Sai. Cả hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ đều lớn hơn $\\dfrac{1}{2}$ nên tổng phần bánh còn lại lớn hơn $1$ cái bánh.' % (a1, b1, a2, b2))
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
