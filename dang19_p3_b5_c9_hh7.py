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

def bt_dang19_p3_b5_c9_hh7(self):
    pairs = [(6, 9, 4), (6, 12, 3), (10, 20, 5), (12, 16, 9), (12, 18, 8)]
    m0, h0, d0 = random.choice(pairs)
    k = random.choice([1, 2])
    m = m0 * k
    h = h0 * k
    d = d0 * k
    bc = 2 * m
    s_abc = m * h
    s_hbc = m * d
    s_diff = m * (h - d)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (5.4,0);\n'
        '\\coordinate (I) at (2.7,0);\n'
        '\\coordinate (A) at (2.7,4.2);\n'
        '\\coordinate (J) at (3.9,2.33);\n'
        '\\coordinate (H) at (2.7,1.56);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(I);\n'
        '\\draw[line width=1pt, dashed] (B)--(H)--(C) (B)--(J);\n'
        '\\draw[line width=0.8pt] (I) rectangle ++(0.22,0.22);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[below] {$I$};\n'
        '\\fill (J) circle (1pt) node[above right] {$J$};\n'
        '\\fill (H) circle (1pt) node[left] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        '''Khung vì kèo mặt tiền của một mái nhà có dạng $\\Delta ABC$ cân tại $A$ với thanh giằng đứng $AI \\perp BC$ ($I \\in BC$), xà ngang $BC = %s\\text{ dm}$ và chiều cao $AI = %s\\text{ dm}$. Hai thanh giằng phụ $BJ \\perp AC$ và $CK \\perp AB$ cắt $AI$ tại điểm $H$, đo được $HI = %s\\text{ dm}$ (như hình vẽ).
%s
Tổng diện tích hai phần tam giác $\\Delta ABH$ và $\\Delta ACH$ bằng bao nhiêu $\\text{dm}^2$?'''
        % (str(bc), str(h), str(d), tikz_code)
    )
    dapan = '\\shortans[0]{$%s$}\n' % str(s_diff)
    loigiai = (
        '''Vì $AI$ là đường cao ứng với cạnh $BC$ nên diện tích cả khung mái $\\Delta ABC$ là:\\\\
$S_{\\Delta ABC} = \\dfrac{1}{2} AI \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ dm}^2$.\\\\
Vì $H$ nằm trên $AI$ và $AI \\perp BC$ tại $I$ nên $HI$ chính là đường cao của $\\Delta HBC$ ứng với cạnh $BC$, do đó:\\\\
$S_{\\Delta HBC} = \\dfrac{1}{2} HI \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ dm}^2$.\\\\
Vậy tổng diện tích hai phần $\\Delta ABH$ và $\\Delta ACH$ là:\\\\
$S_{\\Delta ABH} + S_{\\Delta ACH} = S_{\\Delta ABC} - S_{\\Delta HBC} = %s - %s = %s\\text{ dm}^2$.'''
        % (str(h), str(bc), str(s_abc), str(d), str(bc), str(s_hbc), str(s_abc), str(s_hbc), str(s_diff))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
