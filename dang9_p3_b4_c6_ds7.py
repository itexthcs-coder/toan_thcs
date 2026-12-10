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
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang9_p3_b4_c6_ds7(self):
    def fmt_num(val):
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        return str(val).replace('.', ',')

    # Dạng 9: Kết hợp tỉ lệ nghịch của hai cặp giá trị và hiệu của chúng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            x1 = random.choice([2, 3, 4, 5, 2.5, 4.5, 3.5])
            x2 = random.choice([6, 8, 9, 10, 7.5, 6.5, 12])
            if x1 >= x2:
                continue
            k = random.randint(2, 6)
            y1 = x2 * k
            y2 = x1 * k
            a_val = x1 * y1
            if isinstance(a_val, float) and a_val.is_integer():
                a_val = int(a_val)
            hieu_y = y1 - y2
            if isinstance(hieu_y, float) and hieu_y.is_integer():
                hieu_y = int(hieu_y)
            if isinstance(a_val, int) and isinstance(hieu_y, int):
                kq_str = fmt_num(a_val)
                if -999 < a_val < 9999 and len(kq_str) <= 4:
                    break

        x1_str = fmt_num(x1)
        x2_str = fmt_num(x2)
        y1_str = fmt_num(y1)
        y2_str = fmt_num(y2)

        tabular_info = '''\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
Đại lượng $x$ & $x_1 = %s$ & $x_2 = %s$ \\\\
\\hline
Đại lượng $y$ & $y_1$ & $y_2$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (x1_str, x2_str)

        noidungcauhoi = ('''Cho $x$ và $y$ là hai đại lượng tỉ lệ nghịch. Gọi $x_1, x_2$ là hai giá trị của $x$ và $y_1, y_2$ là hai giá trị tương ứng của $y$. Biết $x_1 = %s$; $x_2 = %s$ và $y_1 - y_2 = %s$. Tính hệ số tỉ lệ $a$ của $x$ và $y$.%s'''
                         % (x1_str, x2_str, hieu_y, tabular_info))

        loigiai = ('''Vì $x$ và $y$ là hai đại lượng tỉ lệ nghịch nên ta có: $x_1 y_1 = x_2 y_2 = a$.\\\\
Suy ra: $%s \\cdot y_1 = %s \\cdot y_2 \\Rightarrow \\dfrac{y_1}{%s} = \\dfrac{y_2}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\
$\\dfrac{y_1}{%s} = \\dfrac{y_2}{%s} = \\dfrac{y_1 - y_2}{%s - %s} = \\dfrac{%s}{%s} = %s$.\\\\
Suy ra: $y_1 = %s \\cdot %s = %s$.\\\\
Do đó hệ số tỉ lệ là: $a = x_1 \\cdot y_1 = %s \\cdot %s = %s$.\\\\
Vậy hệ số tỉ lệ $a = %s$.'''
                   % (x1_str, x2_str, x2_str, x1_str,
                      x2_str, x1_str, x2_str, x1_str, hieu_y, fmt_num(x2 - x1), k,
                      x2_str, k, y1_str,
                      x1_str, y1_str, kq_str, kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    # Xuất câu trắc nghiệm trả lời ngắn chuẩn @sa
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               str(dapan) +
               '\\loigiai{ \n' +
               str(loigiai) +
               '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
