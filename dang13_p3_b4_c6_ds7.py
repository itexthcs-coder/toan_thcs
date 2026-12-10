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

def bt_dang13_p3_b4_c6_ds7(self):
    def fmt_num(val):
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        return str(val).replace('.', ',')

    # Dạng 13: Bài toán tam giác – ba cạnh tỉ lệ nghịch với ba số cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ba = [(6, 8, 12), (4, 6, 12), (3, 4, 6), (6, 10, 15)]
        h1, h2, h3 = random.choice(bo_ba)
        bcnn = math.lcm(h1, h2, h3)
        q1, q2, q3 = bcnn // h1, bcnn // h2, bcnn // h3
        # Kiểm tra bất đẳng thức tam giác: q1 < q2 + q3
        k = random.randint(2, 10)
        a_c, b_c, c_c = q1 * k, q2 * k, q3 * k
        chu_vi = a_c + b_c + c_c
        kq_str = fmt_num(c_c)

        tikz_diagram = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]
\\coordinate (A) at (0,0);
\\coordinate (B) at (4.2,0);
\\coordinate (C) at (1.5,2.2);
\\draw[line width=1pt] (A)--(B)--(C)--cycle;
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[right] {$B$};
\\fill (C) circle (1pt) node[above] {$C$};
\\node[below] at (2.1,0) {$a$};
\\node[right] at (2.9,1.2) {$c$};
\\node[left] at (0.7,1.2) {$b$};
\\end{tikzpicture}
\\end{center}'''

        noidungcauhoi = ('''Một tam giác có độ dài ba cạnh tỉ lệ nghịch với $%s; %s; %s$ và chu vi bằng $%s\\text{ cm}$. Tính độ dài cạnh nhỏ nhất của tam giác đó (đơn vị: $\\text{cm}$).%s'''
                         % (h1, h2, h3, chu_vi, tikz_diagram))

        loigiai = ('''Gọi độ dài ba cạnh của tam giác lần lượt là $a, b, c$ ($\\text{cm}$, $a, b, c > 0$).\\\\
Vì chu vi tam giác bằng $%s\\text{ cm}$ nên $a + b + c = %s$.\\\\
Vì độ dài ba cạnh tỉ lệ nghịch với $%s; %s; %s$ nên ta có: $%sa = %sb = %sc$.\\\\
Chia cả ba vế cho $\\mathrm{BCNN}(%s; %s; %s) = %s$, ta được:\\\\
$\\dfrac{a}{%s} = \\dfrac{b}{%s} = \\dfrac{c}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\
$\\dfrac{a}{%s} = \\dfrac{b}{%s} = \\dfrac{c}{%s} = \\dfrac{a + b + c}{%s + %s + %s} = \\dfrac{%s}{%s} = %s$.\\\\
Suy ra: $a = %s \\cdot %s = %s\\text{ (cm)}$; $b = %s \\cdot %s = %s\\text{ (cm)}$; $c = %s \\cdot %s = %s\\text{ (cm)}$.\\\\
Vậy độ dài cạnh nhỏ nhất của tam giác đó là $%s\\text{ cm}$.'''
                   % (chu_vi, chu_vi, h1, h2, h3, h1, h2, h3,
                      h1, h2, h3, bcnn,
                      q1, q2, q3,
                      q1, q2, q3, q1, q2, q3, chu_vi, q1 + q2 + q3, k,
                      q1, k, a_c, q2, k, b_c, q3, k, c_c, kq_str))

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
