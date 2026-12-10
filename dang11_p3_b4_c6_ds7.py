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

def bt_dang11_p3_b4_c6_ds7(self):
    def fmt_num(val):
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        return str(val).replace('.', ',')

    # Dạng 11: Tìm hệ số tỉ lệ từ biểu thức tuyến tính của hai giá trị y
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            x1 = random.choice([-6, -5, -4, -3, -2])
            x2 = random.choice([2, 3, 4, 5, 6])
            c1 = random.randint(2, 4)
            c2 = random.randint(2, 5)
            # Chọn a là bội của x1 và x2
            bcnn_x = math.lcm(abs(x1), abs(x2))
            m = random.choice([-4, -3, -2, 2, 3, 4])
            a_val = bcnn_x * m
            y1 = a_val // x1
            y2 = a_val // x2
            vp = c1 * y1 + c2 * y2
            kq_str = fmt_num(a_val)
            if vp != 0 and -999 < a_val < 9999 and len(kq_str) <= 4:
                break

        tabular_info = '''\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
$x$ & $x_1 = %s$ & $x_2 = %s$ \\\\
\\hline
$y$ & $y_1 = \\dfrac{a}{%s}$ & $y_2 = \\dfrac{a}{%s}$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (x1, x2, x1, x2)

        noidungcauhoi = ('''Biết $x$ và $y$ là hai đại lượng tỉ lệ nghịch với hệ số tỉ lệ $a$. Khi $x_1 = %s$ và $x_2 = %s$ thì hai giá trị tương ứng $y_1, y_2$ thỏa mãn $%s y_1 + %s y_2 = %s$. Tính giá trị của $a$.%s'''
                         % (x1, x2, c1, c2, vp, tabular_info))

        loigiai = ('''Vì $x$ và $y$ là hai đại lượng tỉ lệ nghịch với hệ số tỉ lệ $a$ nên ta có $y = \\dfrac{a}{x}$.\\\\
Khi $x_1 = %s$ thì $y_1 = \\dfrac{a}{%s}$.\\\\
Khi $x_2 = %s$ thì $y_2 = \\dfrac{a}{%s}$.\\\\
Thay $y_1, y_2$ vào biểu thức $%s y_1 + %s y_2 = %s$, ta được:\\\\
$%s \\cdot \\dfrac{a}{%s} + %s \\cdot \\dfrac{a}{%s} = %s$.\\\\
Quy đồng mẫu số và giải phương trình tìm $a$, ta được:\\\\
$\\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) a = %s \\Rightarrow a = %s$.\\\\
Vậy giá trị của $a$ là $%s$.'''
                   % (x1, x1, x2, x2,
                      c1, c2, vp,
                      c1, x1, c2, x2, vp,
                      c1, x1, c2, x2, vp, kq_str, kq_str))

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
