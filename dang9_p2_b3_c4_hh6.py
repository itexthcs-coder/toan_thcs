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

def bt_dang9_p2_b3_c4_hh6(self):
    ab = randint(6, 12)
    bm = randint(4, 9)
    mc = randint(4, 9)
    bc = bm + mc
    s_hcn = ab * bc
    s_hbh = mc * ab
    s_2tg = bm * ab

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0); \\coordinate (D) at (4.0,0);\n'
        '\\coordinate (C) at (4.0,2.0); \\coordinate (B) at (0,2.0);\n'
        '\\coordinate (M) at (1.7,2.0); \\coordinate (N) at (2.3,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(M) (C)--(N);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$}; \\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$}; \\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$. '
        'Lấy điểm $M$ trên cạnh $BC$ và điểm $N$ trên cạnh $AD$ sao cho $BM = ND = %s\\text{ cm}$ tạo thành hình bình hành $AMCN$ (như hình vẽ). '
        'Xét tính đúng sai của các khẳng định sau:\n%s' % (ab, bc, bm, tikz)
    )

    p1 = [
        ('\\True Độ dài đoạn thẳng $MC$ bằng $%s\\text{ cm}$' % mc,
         'Đúng. Ta có $MC = BC - BM = %s - %s = %s\\text{ (cm)}$.' % (bc, bm, mc)),
        ('Độ dài đoạn thẳng $MC$ bằng $%s\\text{ cm}$' % (mc + 2),
         'Sai. Ta có $MC = %s - %s = %s\\text{ (cm)}$.' % (bc, bm, mc)),
    ]
    p2 = [
        ('\\True Diện tích hình chữ nhật $ABCD$ bằng $%s\\text{ cm}^2$' % s_hcn,
         'Đúng. Diện tích hình chữ nhật $ABCD$ là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (ab, bc, s_hcn)),
        ('Diện tích hình chữ nhật $ABCD$ bằng $%s\\text{ cm}^2$' % (2 * (ab + bc)),
         'Sai. $%s$ là chu vi hình chữ nhật; diện tích đúng là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (2 * (ab + bc), ab, bc, s_hcn)),
    ]
    p3 = [
        ('\\True Diện tích hình bình hành $AMCN$ bằng $%s\\text{ cm}^2$' % s_hbh,
         'Đúng. Hình bình hành $AMCN$ có cạnh đáy $AN = MC = %s\\text{ cm}$ và chiều cao tương ứng bằng $AB = %s\\text{ cm}$, nên $S_{AMCN} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (mc, ab, mc, ab, s_hbh)),
        ('Diện tích hình bình hành $AMCN$ bằng $%s\\text{ cm}^2$' % (bm * ab),
         'Sai. Cạnh đáy của hình bình hành $AMCN$ là $AN = MC = %s\\text{ cm}$, nên diện tích là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (mc, mc, ab, s_hbh)),
    ]
    p4 = [
        ('\\True Tổng diện tích hai tam giác $ABM$ và $CDN$ bằng $%s\\text{ cm}^2$' % s_2tg,
         'Đúng. Tổng diện tích hai tam giác là $S_{ABCD} - S_{AMCN} = %s - %s = %s\\text{ (cm}^2\\text{)}$.' % (s_hcn, s_hbh, s_2tg)),
        ('Tổng diện tích hai tam giác $ABM$ và $CDN$ bằng $%s\\text{ cm}^2$' % (s_2tg // 2),
         'Sai. Mỗi tam giác có diện tích $\\dfrac{1}{2} \\cdot %s \\cdot %s$, nên tổng diện tích hai tam giác là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.' % (ab, bm, ab, bm, s_2tg)),
    ]
    return pack_tf_question(noidungcauhoi, [p1, p2, p3, p4])
