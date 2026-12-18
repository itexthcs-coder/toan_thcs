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

def bt_dang19_p3_b2_c10_hh7(self):
    combos = [
        (35, 25, 12, 20, 7.2),
        (30, 20, 12, 25, 7.5),
        (40, 20, 14, 20, 8.4),
        (32, 18, 16, 20, 8.0),
        (30, 20, 18, 20, 9.0),
        (25, 15, 14, 20, 5.6)
    ]
    a, b, h_day, h_lt, V_lit = random.choice(combos)
    s_day = ((a + b) * h_day) // 2
    V_cm3 = s_day * h_lt
    V_lit_s = fmt_num(V_lit)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.72, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (2.8,0);\n'
        '\\coordinate (C) at (2.0,1.4);\n'
        '\\coordinate (D) at (0,1.4);\n'
        '\\coordinate (A1) at (2.8,1.1);\n'
        '\\coordinate (B1) at (5.6,1.1);\n'
        '\\coordinate (C1) at (4.8,2.5);\n'
        '\\coordinate (D1) at (2.8,2.5);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (B)--(B1)--(C1)--(C) (D)--(D1)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(A1)--(B1) (A1)--(D1);\n'
        '\\draw[line width=0.8pt] (0,0) rectangle ++(0.22,0.22);\n'
        '\\node[above] at (1.0,1.4) {$%s\\text{ cm}$};\n'
        '\\node[below] at (1.4,0) {$%s\\text{ cm}$};\n'
        '\\node[left] at (0,0.7) {$%s\\text{ cm}$};\n'
        '\\node[below right] at (4.2,0.55) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(b), str(a), str(h_day), str(h_lt))

    noidungcauhoi = (
        '''Một chiếc khay nhựa đựng linh kiện có dạng hình lăng trụ đứng tứ giác, mặt đáy là hình thang vuông có hai đáy lần lượt là $%s\\text{ cm}$, $%s\\text{ cm}$, chiều cao hình thang bằng $%s\\text{ cm}$ và chiều rộng khay bằng $%s\\text{ cm}$ (như hình vẽ).
%s
Dung tích của chiếc khay nhựa đó bằng bao nhiêu lít?'''
        % (str(a), str(b), str(h_day), str(h_lt), tikz_code)
    )
    dapan = '\\shortans[0]{$%s$}\n' % V_lit_s
    loigiai = (
        '''Diện tích mặt đáy hình thang vuông là $S_{\\text{đáy}} = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ cm}^2$.\\\\
Thể tích của khay nhựa là $V = %s \\cdot %s = %s\\text{ cm}^3 = %s\\text{ dm}^3 = %s$ lít.'''
        % (str(a), str(b), str(h_day), str(s_day), str(s_day), str(h_lt), str(V_cm3), V_lit_s, V_lit_s)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
