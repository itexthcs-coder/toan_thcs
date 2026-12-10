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

def bt_dang3_p3_b4_c6_ds7(self):
    def fmt_num(val):
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        return str(val).replace('.', ',')

    # Dạng 3: Tìm giá trị biến thông qua quan hệ bắc cầu (tỉ lệ nghịch - tỉ lệ thuận)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            x_val = random.choice([i for i in range(-30, 31) if i not in [0, 1, -1]])
            k2 = random.choice([0.2, 0.4, 0.5, 1.5, 2.5, 2, 3, 4, 5])
            z_val = random.choice([2, 4, 5, 6, 8, 10, 12, 15, 20])
            y_val = k2 * z_val
            if isinstance(y_val, float) and y_val.is_integer():
                y_val = int(y_val)
            a_val = x_val * y_val
            if isinstance(a_val, float) and a_val.is_integer():
                a_val = int(a_val)
            kq_str = fmt_num(x_val)
            if isinstance(a_val, int) and -999 < x_val < 9999 and len(kq_str) <= 4:
                break

        a_str = fmt_num(a_val)
        k2_str = fmt_num(k2)
        z_str = fmt_num(z_val)
        y_str = fmt_num(y_val)

        tikz_diagram = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt] (0,0) rectangle (2.2,0.8);
\\node at (1.1,0.4) {$x \\cdot y = %s$};
\\draw[line width=1pt] (3.8,0) rectangle (6.2,0.8);
\\node at (5.0,0.4) {$y = %s \\cdot z$};
\\draw[->, line width=1pt] (2.2,0.4) -- (3.8,0.4);
\\end{tikzpicture}
\\end{center}''' % (a_str, k2_str)

        noidungcauhoi = ('''Cho $x$ tỉ lệ nghịch với $y$ theo hệ số tỉ lệ $%s$, và $y$ tỉ lệ thuận với $z$ theo hệ số tỉ lệ $%s$. Khi $z = %s$ thì giá trị của $x$ bằng bao nhiêu?%s'''
                         % (a_str, k2_str, z_str, tikz_diagram))

        loigiai = ('''Vì $y$ tỉ lệ thuận với $z$ theo hệ số tỉ lệ $%s$ nên ta có: $y = %s \\cdot z$.\\\\
Khi $z = %s$, giá trị của $y$ là: $y = %s \\cdot %s = %s$.\\\\
Vì $x$ tỉ lệ nghịch với $y$ theo hệ số tỉ lệ $%s$ nên $x \\cdot y = %s$, suy ra $x = \\dfrac{%s}{y}$.\\\\
Thay $y = %s$ vào biểu thức trên, ta được: $x = \\dfrac{%s}{%s} = %s$.\\\\
Vậy giá trị của $x$ bằng $%s$.'''
                   % (k2_str, k2_str, z_str, k2_str, z_str, y_str, a_str, a_str, a_str, y_str, a_str, y_str, kq_str, kq_str))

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
