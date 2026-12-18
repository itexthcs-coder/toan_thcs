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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D



def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang17_p3_b1_c10_hh7(self):
    combos = [
        (2.0, 1.5, 0.8, 120, 60, 1.2),
        (2.0, 1.2, 0.5, 60, 90, 1.25),
        (2.5, 1.6, 0.5, 100, 140, 1.2),
        (2.5, 1.2, 0.8, 120, 105, 1.5),
        (2.0, 1.5, 0.6, 90, 150, 1.6)
    ]
    a, b, h1, n1, n2, H = random.choice(combos)
    tot_n = n1 + n2
    tot_lit = 20 * tot_n
    tot_m3 = tot_lit / 1000.0
    a_s = fmt_num(a)
    b_s = fmt_num(b)
    h1_s = fmt_num(h1)
    H_s = fmt_num(H)
    tm3_s = fmt_num(tot_m3)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (D) at (5.4,1.0);\n'
        '\\coordinate (A) at (1.0,1.0);\n'
        '\\coordinate (B1) at (0,2.6);\n'
        '\\coordinate (C1) at (4.4,2.6);\n'
        '\\coordinate (D1) at (5.4,3.6);\n'
        '\\coordinate (A1) at (1.0,3.6);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\draw[line width=0.8pt, dashed] (0,1.4)--(4.4,1.4)--(5.4,2.4);\n'
        '\\node[below] at (2.2,0) {$%s\\text{ m}$};\n'
        '\\node[left] at (0,0.7) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (a_s, h1_s)

    noidungcauhoi = (
        '''Một bể nước dạng hình hộp chữ nhật có chiều dài $%s\\text{ m}$. Lúc đầu bể không có nước; sau khi đổ vào bể $%s$ thùng nước (mỗi thùng chứa $20$ lít) thì mực nước dâng cao $%s\\text{ m}$ (như hình vẽ). Người ta đổ thêm $%s$ thùng nước cùng loại nữa thì vừa đầy bể.
%s
Chiều cao của bể nước bằng bao nhiêu mét?'''
        % (a_s, str(n1), h1_s, str(n2), tikz_code)
    )
    dapan = '\\shortans[0]{$%s$}\n' % H_s
    loigiai = (
        '''Thể tích nước đổ vào lần đầu là $%s \\cdot 20 = %s$ lít $= %s\\text{ m}^3$.\\\\
Chiều rộng của bể nước là $b = \\dfrac{%s}{%s \\cdot %s} = %s\\text{ m}$.\\\\
Tổng cộng để đầy bể cần $%s + %s = %s$ thùng, tức thể tích bể là $%s \\cdot 20 = %s$ lít $= %s\\text{ m}^3$.\\\\
Vậy chiều cao của bể nước là $H = \\dfrac{%s}{%s \\cdot %s} = %s\\text{ m}$.'''
        % (str(n1), str(20 * n1), fmt_num(20 * n1 / 1000.0), fmt_num(20 * n1 / 1000.0), a_s, h1_s, b_s, str(n1), str(n2), str(tot_n), str(tot_n), str(tot_lit), tm3_s, tm3_s, a_s, b_s, H_s)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
