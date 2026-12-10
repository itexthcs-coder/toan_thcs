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

def bt_dang6_p3_b4_c6_ds7(self):
    def fmt_num(val):
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        return str(val).replace('.', ',')

    # Dạng 6: Tìm ba số tỉ lệ nghịch với điều kiện hiệu hai số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ba = [(4, 6, 9), (3, 4, 6), (2, 5, 10), (4, 6, 12), (6, 8, 12)]
        p1, p2, p3 = random.choice(bo_ba)
        bcnn = math.lcm(p1, p2, p3)
        q1, q2, q3 = bcnn // p1, bcnn // p2, bcnn // p3
        k = random.randint(3, 15)
        x_val, y_val, z_val = q1 * k, q2 * k, q3 * k
        hieu_xz = x_val - z_val
        kq_str = fmt_num(y_val)

        tikz_diagram = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]
\\draw[line width=1pt] (0,0) -- (6,0);
\\fill (0,0) circle (1pt) node[below] {$0$};
\\fill (2.2,0) circle (1pt) node[above] {$z$};
\\fill (3.8,0) circle (1pt) node[above] {$y$};
\\fill (5.5,0) circle (1pt) node[above] {$x$};
\\draw[<->, line width=1pt] (2.2,-0.35) -- (5.5,-0.35) node[midway, below] {$x - z = %s$};
\\end{tikzpicture}
\\end{center}''' % (hieu_xz)

        noidungcauhoi = ('''Biết ba số $x, y, z$ thỏa mãn $%sx = %sy = %sz$ và $x - z = %s$. Tính giá trị của $y$.%s'''
                         % (p1, p2, p3, hieu_xz, tikz_diagram))

        loigiai = ('''Ta có $%sx = %sy = %sz$. Chia cả ba vế cho $\\mathrm{BCNN}(%s; %s; %s) = %s$, ta được:\\\\
$\\dfrac{%sx}{%s} = \\dfrac{%sy}{%s} = \\dfrac{%sz}{%s} \\Leftrightarrow \\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\
$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s} = \\dfrac{x - z}{%s - %s} = \\dfrac{%s}{%s} = %s$.\\\\
Suy ra $y = %s \\cdot %s = %s$.\\\\
Vậy giá trị của $y$ là $%s$.'''
                   % (p1, p2, p3, p1, p2, p3, bcnn,
                      p1, bcnn, p2, bcnn, p3, bcnn, q1, q2, q3,
                      q1, q2, q3, q1, q3, hieu_xz, q1 - q3, k,
                      q2, k, y_val, kq_str))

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
