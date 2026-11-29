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


def bt_dang20_p3_b5_c9_hh8(self):
    # Dạng 20: Ứng dụng thực tế - Tính chiều dài thanh giằng ngang của thang chữ A
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        m = random.randint(2, 4)
        n = m + random.randint(1, 2)
        t = Decimal(random.randint(4, 6)) / Decimal(10)
        am = Decimal(m) * t
        ab = Decimal(n) * t
        u = Decimal(random.randint(2, 3)) / Decimal(10)
        mn = Decimal(m) * u
        bc = Decimal(n) * u
        
        ab_s = str(ab).replace('.', ',')
        bc_s = str(bc).replace('.', ',')
        am_s = str(am).replace('.', ',')
        mn_s = str(mn).replace('.', ',')
        
        hinhve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (2.8,0);\n'
            '\\coordinate (A) at (1.4,3.4);\n'
            '\\coordinate (M) at ($(A)!0.6!(B)$);\n'
            '\\coordinate (N) at ($(A)!0.6!(C)$);\n'
            '\\draw[line width=1pt] (B)--(A)--(C) (M)--(N);\n'
            '\\draw[line width=1pt, dashed] (B)--(C);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (M) circle (1pt) node[left] {$M$};\n'
            '\\fill (N) circle (1pt) node[right] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Một chiếc thang chữ A khi mở ra tạo thành hai chân thang bằng nhau $AB = AC = %s\\text{ m}$, khoảng cách giữa hai chân thang trên mặt đất là $BC = %s\\text{ m}$. Để tăng độ chắc chắn, nhà sản xuất lắp thêm một thanh giằng ngang $MN$ song song với mặt đất ($M \\in AB, N \\in AC$) cách đỉnh $A$ một đoạn $AM = %s\\text{ m}$. Tính chiều dài của thanh giằng ngang $MN$ (đơn vị: m).%s'''
            % (ab_s, bc_s, am_s, hinhve)
        )
        
        loigiai = (
            '''Vì thanh giằng $MN$ song song với mặt đất nên $MN // BC$.\\
Xét tam giác $ABC$ có $MN // BC$ nên $\\triangle AMN \\backsim \\triangle ABC$.\\
Suy ra tỉ số đồng dạng $\\dfrac{MN}{BC} = \\dfrac{AM}{AB} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\
Vậy chiều dài của thanh giằng ngang $MN$ là:\\
$MN = \\dfrac{%s}{%s} \\cdot %s = %s\\text{ (m)}$.'''
            % (am_s, ab_s, m, n, m, n, bc_s, mn_s)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % str(mn_s)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
