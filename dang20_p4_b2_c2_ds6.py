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

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang20_p4_b2_c2_ds6(self):
    # Rectangular walkway paved with bricks: length L (dm) and width W (dm), divisible by 5 and 9 or 2 and 3
    # Let's make a crisp problem: path length L = 90*k1 (cm) -> divide into 9 dm or 5 dm stones!
    # Wait: let's use L = 45 * k dm (divisible by 5 and 9) and W = 18 * m dm (divisible by 2 and 9)
    k = random.randint(2, 4)
    m = random.randint(2, 3)
    L_len = 45 * k
    W_len = 18 * m

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (5.0,0);\n"
        "\\coordinate (C) at (5.0,1.6);\n"
        "\\coordinate (D) at (0,1.6);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n"
        "\\fill (A) circle (1pt) node[below left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below right] {$B$};\n"
        "\\fill (C) circle (1pt) node[above right] {$C$};\n"
        "\\fill (D) circle (1pt) node[above left] {$D$};\n"
        "\\node[below] at (2.5,0) {$%s$ dm};\n"
        "\\node[left] at (0,0.8) {$%s$ dm};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    ) % (L_len, W_len)

    noidungcauhoi = (
        "Một sân chơi hình chữ nhật $ABCD$ có chiều dài $%s$ dm và chiều rộng $%s$ dm như hình vẽ:\n%s\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Dựa vào dấu hiệu chia hết, hãy cho biết chiều dài $%s$ dm có chia hết cho cả $5$ và $9$ không? Chiều rộng $%s$ dm có chia hết cho cả $2$ và $9$ không?\n"
        "\\item Người ta lát kín sân chơi bằng các viên gạch hình chữ nhật kích thước $9$ dm $\\times$ $9$ dm (hay gạch vuông cạnh $9$ dm). Hỏi sân chơi có lát vừa khít (không phải cắt gạch) được không? Nếu được thì cần dùng bao nhiêu viên gạch?\n"
        "\\end{enumEX}"
        % (L_len, W_len, tikz, L_len, W_len)
    )
    n_L = L_len // 9
    n_W = W_len // 9
    total_bricks = n_L * n_W
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Xét theo dấu hiệu chia hết:\\\\\n"
        "- Chiều dài $%s$ dm có chữ số tận cùng là $%s$ (nên chia hết cho $5$) và tổng các chữ số bằng $%s \\vdots 9$ (nên chia hết cho $9$).\\\\\n"
        "- Chiều rộng $%s$ dm có chữ số tận cùng là $%s$ (chẵn, nên chia hết cho $2$) và tổng các chữ số bằng $%s \\vdots 9$ (nên chia hết cho $9$).\n"
        "\\item Vì cả chiều dài $%s$ dm và chiều rộng $%s$ dm đều chia hết cho $9$ nên có thể lát vừa khít sân chơi bằng các viên gạch vuông cạnh $9$ dm mà không cần cắt gạch.\\\\\n"
        "Số hàng gạch theo chiều dài là $%s : 9 = %s$ (viên); theo chiều rộng là $%s : 9 = %s$ (viên).\\\\\n"
        "Tổng số viên gạch cần dùng là: $%s \\cdot %s = %s$ (viên).\n"
        "\\end{enumEX}"
        % (
            L_len, L_len % 10, sum(int(c) for c in str(L_len)),
            W_len, W_len % 10, sum(int(c) for c in str(W_len)),
            L_len, W_len, L_len, n_L, W_len, n_W, n_L, n_W, total_bricks
        )
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
