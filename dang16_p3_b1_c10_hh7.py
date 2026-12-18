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

def bt_dang16_p3_b1_c10_hh7(self):
    a = random.choice([3, 4, 5])
    b = random.choice([2, 3])
    while b >= a:
        a = 4
        b = 2
    c_val = random.choice([1.5, 2.0, 2.5])
    gia = random.choice([15, 20, 25, 30])
    s_xq = 2 * (a + b) * c_val
    tien = int(round(s_xq * gia))
    while tien > 999:
        gia = 15
        tien = int(round(s_xq * gia))
    c_s = fmt_num(c_val)
    sxq_s = fmt_num(s_xq)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (D) at (5.4,1.1);\n'
        '\\coordinate (A) at (1.2,1.1);\n'
        '\\coordinate (B1) at (0,2.2);\n'
        '\\coordinate (C1) at (4.2,2.2);\n'
        '\\coordinate (D1) at (5.4,3.3);\n'
        '\\coordinate (A1) at (1.2,3.3);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\node[below] at (2.1,0) {$%s\\text{ m}$};\n'
        '\\node[below right] at (4.8,0.55) {$%s\\text{ m}$};\n'
        '\\node[right] at (5.4,2.2) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a), str(b), c_s)

    noidungcauhoi = (
        '''Bác An thuê thợ sơn xung quanh bốn mặt ngoài của một thành bể nước dạng hình hộp chữ nhật có chiều dài $%s\\text{ m}$, chiều rộng $%s\\text{ m}$ và chiều cao $%s\\text{ m}$ (như hình vẽ).
%s
Biết giá tiền công sơn là $%s$ nghìn đồng mỗi mét vuông. Bác An phải trả tổng cộng bao nhiêu nghìn đồng?'''
        % (str(a), str(b), c_s, tikz_code, str(gia))
    )
    dapan = '\\shortans[0]{$%s$}\n' % str(tien)
    loigiai = (
        '''Diện tích xung quanh bốn mặt ngoài thành bể là $S_{\\text{xq}} = 2(%s + %s) \\cdot %s = %s\\text{ m}^2$.\\\\
Số tiền công bác An phải trả là $%s \\cdot %s = %s$ (nghìn đồng).'''
        % (str(a), str(b), c_s, sxq_s, sxq_s, str(gia), str(tien))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
