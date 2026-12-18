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


def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang11_p1_b2_c10_hh7(self):
    while True:
        a = random.randint(4, 8)
        b = random.randint(4, 8)
        c = random.randint(4, 8)
        if a + b > c and a + c > b and b + c > a and len({a, b, c}) >= 2:
            break
    h = random.randint(5, 11)
    C = a + b + c
    sxq = C * h
    nhieu = [(a + b) * h, a * h, (C * h) // 2 if (C * h) % 2 == 0 else C * h + 10]
    cand = []
    for x in nhieu:
        if x != sxq and x > 0 and x not in cand:
            cand.append(x)
    extra = 8
    while len(cand) < 3:
        v = sxq + extra
        if v not in cand and v != sxq:
            cand.append(v)
        extra += 8
    s = ['$%s\\text{ cm}^2$' % str(cand[i]) for i in range(3)]
    da = '$%s\\text{ cm}^2$' % str(sxq)
    opts = ['\\True ' + da] + s
    random.shuffle(opts)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.68, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(6.6,0)--(6.6,2.6)--(0,2.6)--cycle;\n'
        '\\draw[line width=1pt] (2.2,0)--(2.2,2.6) (4.6,0)--(4.6,2.6);\n'
        '\\draw[line width=1pt] (0,2.6)--(1.1,4.0)--(2.2,2.6);\n'
        '\\draw[line width=1pt] (0,0)--(1.1,-1.4)--(2.2,0);\n'
        '\\node[below] at (1.1,0) {$%s\\text{ cm}$};\n'
        '\\node[below] at (3.4,0) {$%s\\text{ cm}$};\n'
        '\\node[below] at (5.6,0) {$%s\\text{ cm}$};\n'
        '\\node[right] at (6.6,1.3) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a), str(b), str(c), str(h))

    noidungcauhoi = (
        '''Cho hình khai triển của một hình lăng trụ đứng tam giác với các kích thước như hình vẽ dưới đây. Khi gấp lại thành hình lăng trụ đứng, diện tích xung quanh của hình lăng trụ đứng đó bằng
%s'''
        % tikz_code
    )
    loigiai = (
        '''Từ hình khai triển, ba cạnh của tam giác đáy lần lượt dài $%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$ và chiều cao lăng trụ là $h = %s\\text{ cm}$.\\\\
Chu vi mặt đáy là $C = %s + %s + %s = %s\\text{ cm}$.\\\\
Diện tích xung quanh là $S_{\\text{xq}} = C \\cdot h = %s \\cdot %s = %s\\text{ cm}^2$.'''
        % (str(a), str(b), str(c), str(h), str(a), str(b), str(c), str(C), str(C), str(h), str(sxq))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(opts[0]) + '}\n' +
        '{' + str(opts[1]) + '}\n' +
        '{' + str(opts[2]) + '}\n' +
        '{' + str(opts[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
