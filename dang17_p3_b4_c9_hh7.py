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

def bt_dang17_p3_b4_c9_hh7(self):
    r_val = random.randint(4, 15)
    half_p = random.randint(6 * r_val + 4, 6 * r_val + 20)
    P = 2 * half_p
    S = half_p * r_val
    total_pipe = 3 * r_val

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (6,0);\n'
        '\\coordinate (A) at (2.2,4);\n'
        '\\coordinate (I) at (2.43,1.35);\n'
        '\\coordinate (H) at (2.43,0);\n'
        '\\coordinate (K) at (3.44,2.69);\n'
        '\\coordinate (L) at (1.24,2.25);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt, dashed] (I)--(H) (I)--(K) (I)--(L);\n'
        '\\draw[line width=0.8pt] (H) rectangle ++(0.22,0.22);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[above right] {$I$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (K) circle (1pt) node[above right] {$K$};\n'
        '\\fill (L) circle (1pt) node[above left] {$L$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
    )

    noidungcauhoi = (
        '''Ba tuyến đường thẳng cắt nhau tạo thành một khu đất hình tam giác $ABC$ có chu vi bằng $%s\\text{ m}$ và diện tích bằng $%s\\text{ m}^2$. Người ta đặt một trạm cấp nước tại điểm $I$ bên trong khu đất sao cho $I$ cách đều cả ba tuyến đường và lắp đặt ba đường ống dẫn thẳng vuông góc tới các đường tại $H, K, L$ (như hình vẽ).
%sTổng chiều dài của ba đoạn ống $IH + IK + IL$ bằng bao nhiêu mét?'''
        % (str(P), str(S), tikz_code)
    )
    dapan = '\\shortans[0]{$%s$}\n' % str(total_pipe)
    loigiai = (
        '''Vì $I$ nằm bên trong $\\Delta ABC$ và cách đều ba cạnh nên $I$ là giao điểm ba đường phân giác của $\\Delta ABC$ và $IH = IK = IL = r\\text{ (m)}$.\\\\
Diện tích khu đất $\\Delta ABC$ là tổng diện tích ba tam giác $IAB, IBC, ICA$:\\\\
$S_{\\Delta ABC} = \\dfrac{1}{2}r(AB + BC + CA) \\Rightarrow %s = \\dfrac{1}{2} \\cdot r \\cdot %s = %s \\cdot r$.\\\\
Suy ra $r = \\dfrac{%s}{%s} = %s\\text{ m}$.\\\\
Vậy tổng chiều dài ba đoạn ống dẫn là $IH + IK + IL = 3r = 3 \\cdot %s = %s\\text{ m}$.'''
        % (str(S), str(P), str(half_p), str(S), str(half_p), str(r_val), str(r_val), str(total_pipe))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
