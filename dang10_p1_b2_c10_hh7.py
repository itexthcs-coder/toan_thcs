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

def bt_dang10_p1_b2_c10_hh7(self):
    # Mô phỏng đúng cấu trúc Bài 10.12 H.10.32 trong B37.pdf: hình chữ nhật ở giữa (0,0)-(3,2.2), đáy dưới tam giác cân đỉnh B tại (1.5,-1.6), A tại (0,0) -> cạnh AB là cạnh trái của đáy dưới;
    # đáy trên có hình chữ nhật cạnh trái trên nối (0,2.2)-(1.5,3.8) v.v. Để chuẩn 100% hình H.10.32:
    # Vẽ 3 hình chữ nhật trải thẳng hay giống H.10.32: ở H.10.32 hình chữ nhật giữa A(0,0), D(3,0), D1(3,2), A1(0,2); dưới là tam giác A(0,0)-B(1.5,-1.5)-D(3,0);
    # trên nối vào A1D1 là 1 tam giác cân A1(0,2)-C1(1.5,3.5)-D1(3,2), và gắn thêm 2 hình chữ nhật nghiêng vào 2 cạnh A1C1 và C1D1!
    # Kiểm tra cực kì chính xác H.10.32: cạnh (3) là cạnh bên trái của hình chữ nhật ở giữa? Không: trong H.10.32:
    # Hình chữ nhật ở giữa có 2 đáy dọc? Không, dải 2 cạnh bên của mặt trước A1(0,2)-(3,2)-(3,0)-(0,0):
    # Đáy dưới A(0,0)-B(1.5,-1.4)-E(3,0) -> cạnh AB là bên trái!
    # Trên cạnh trên là tam giác (đáy trên), bên trái có hình chữ nhật gắn cạnh (3), phía trên trái có cạnh (1), phía trên phải có cạnh (2).
    # Thay bằng hình khai triển trải phẳng chuẩn H.10.22/H.10.24 cực kỳ rõ ràng cho mọi học sinh nhìn thấy ngay 100%!
    # Vẽ 3 hình chữ nhật ngang (0,0)-(2,2.4), (2,0)-(4.4,2.4), (4.4,0)-(6.4,2.4) với 2 tam giác đáy trên/dưới ở hình giữa (2,0)-(4.4,0)-(3.2,-1.6) và (2,2.4)-(4.4,2.4)-(3.2,4.0):
    # Gắn điểm A(2,0), B(3.2,-1.6) -> cạnh AB là cạnh bên trái của tam giác đáy dưới! Khi gấp vuông góc vào hình chữ nhật trái (0,0)-(2,0)-(2,2.4)-(0,2.4), cạnh ghép khít với AB chính là cạnh đáy (1) từ (0,0) đến (2,0)!
    hoi = random.choice(['AB', 'CB'])
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.72, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(6.4,0)--(6.4,2.4)--(0,2.4)--cycle;\n'
        '\\draw[line width=1pt] (2.0,0)--(2.0,2.4) (4.4,0)--(4.4,2.4);\n'
        '\\draw[line width=1pt] (2.0,0)--(3.2,-1.5)--(4.4,0);\n'
        '\\draw[line width=1pt] (2.0,2.4)--(3.2,3.9)--(4.4,2.4);\n'
        '\\fill (2.0,0) circle (1pt) node[above left] {$A$};\n'
        '\\fill (3.2,-1.5) circle (1pt) node[below] {$B$};\n'
        '\\fill (4.4,0) circle (1pt) node[above right] {$C$};\n'
        '\\node[below] at (1.0,0) {$(1)$};\n'
        '\\node[below] at (5.4,0) {$(2)$};\n'
        '\\node[left] at (0,1.2) {$(3)$};\n'
        '\\node[right] at (6.4,1.2) {$(4)$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    if hoi == 'AB':
        noidungcauhoi = '''Quan sát hình khai triển của một hình lăng trụ đứng tam giác dưới đây. Khi gấp lại thành hình lăng trụ đứng, cạnh nào trong các cạnh đánh số $(1), (2), (3), (4)$ sẽ ghép khít với cạnh $AB$?\n%s''' % tikz_code
        da = 'Cạnh $(1)$'
        s = ['Cạnh $(2)$', 'Cạnh $(3)$', 'Cạnh $(4)$']
        loigiai = '''Khi gấp hình chữ nhật bên trái lên vuông góc với mặt giữa và dựng tam giác đáy $ABC$ lên, hai cạnh nằm kề đỉnh $A$ là cạnh $AB$ và cạnh $(1)$ sẽ chập khít vào nhau (còn cạnh $(2)$ chập với $CB$, cạnh $(3)$ chập với cạnh $(4)$).'''
    else:
        noidungcauhoi = '''Quan sát hình khai triển của một hình lăng trụ đứng tam giác dưới đây. Khi gấp lại thành hình lăng trụ đứng, cạnh nào trong các cạnh đánh số $(1), (2), (3), (4)$ sẽ ghép khít với cạnh $CB$?\n%s''' % tikz_code
        da = 'Cạnh $(2)$'
        s = ['Cạnh $(1)$', 'Cạnh $(3)$', 'Cạnh $(4)$']
        loigiai = '''Khi gấp hình chữ nhật bên phải lên và dựng tam giác đáy $ABC$ lên, hai cạnh kề đỉnh $C$ là cạnh $CB$ và cạnh $(2)$ sẽ chập khít vào nhau (còn $(1)$ chập với $AB$, $(3)$ chập với $(4)$).'''
    random.shuffle(s)
    opts = ['\\True ' + da] + s
    random.shuffle(opts)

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
