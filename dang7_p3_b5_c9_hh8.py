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


def bt_dang7_p3_b5_c9_hh8(self):
    # Dạng 7: Tính khoảng cách từ chân đường phân giác đến cạnh góc vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_pythagore = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]
        m, n, p = random.choice(bo_pythagore)
        k = random.randint(2, 4)
        ab = m * k
        ac = n * k
        bc = p * k
        
        # DH = (AB * AC) / (AB + AC)
        tu = ab * ac
        mau = ab + ac
        dh_val = Decimal(tu) / Decimal(mau)
        kq = dh_val.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')
        
        hinhve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,3);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (D) at (1.714,1.714);\n'
            '\\coordinate (H) at (0,1.714);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (D)--(H);\n'
            '\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n'
            '\\draw[line width=1pt] (0,1.934)--(0.22,1.934)--(0.22,1.714);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (H) circle (1pt) node[left] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho tam giác $ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Đường phân giác trong của góc $A$ cắt cạnh $BC$ tại $D$. Từ $D$ kẻ đường thẳng vuông góc với $AB$ tại $H$. Tính độ dài đoạn thẳng $DH$ (làm tròn đến hàng phần trăm, đơn vị: cm).%s'''
            % (ab, ac, bc, hinhve)
        )
        
        loigiai = (
            '''Ta có $AB^2 + AC^2 = %s^2 + %s^2 = %s = %s^2 = BC^2$.\\
Theo định lí Pythagore đảo thì tam giác $ABC$ vuông tại $A$.\\
Vì $AD$ là đường phân giác của góc $A$ nên $\\dfrac{BD}{DC} = \\dfrac{AB}{AC} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$, suy ra $\\dfrac{BD}{BC} = \\dfrac{%s}{%s + %s} = \\dfrac{%s}{%s}$.\\
Xét tam giác $ABC$ có $DH // AC$ (cùng vuông góc với $AB$) nên $\\triangle BHD \\backsim \\triangle BAC$.\\
Do đó $\\dfrac{DH}{AC} = \\dfrac{BD}{BC} = \\dfrac{%s}{%s} \\Rightarrow DH = \\dfrac{%s \\cdot %s}{%s} = \\dfrac{%s}{%s} \\approx %s\\text{ (cm)}$.'''
            % (ab, ac, bc**2, bc, ab, ac, m, n, m, m, n, m, m + n,
               m, m + n, m, ac, m + n, tu, mau, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % str(kq_str)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
