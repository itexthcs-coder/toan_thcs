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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang1_p4_b1_c4_hh7(self):
    # Dạng 1: Tìm số đo các góc của tam giác khi biết tỉ lệ ba góc và phân loại tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ratios = random.choice([
            (1, 2, 3), (2, 3, 4), (1, 1, 2), (1, 3, 5), (2, 3, 5),
            (3, 4, 5), (1, 2, 6), (2, 5, 5), (1, 4, 4), (3, 5, 7)
        ])
        r1, r2, r3 = ratios
        s = r1 + r2 + r3
        k = 180 // s
        A = r1 * k
        B = r2 * k
        C = r3 * k
        max_g = max(A, B, C)
        if max_g < 90:
            loai = 'tam giác nhọn'
            giai_thich = 'ba góc đều nhỏ hơn $90^\\circ$'
        elif max_g == 90:
            loai = 'tam giác vuông'
            giai_thich = 'có một góc bằng $90^\\circ$'
        else:
            loai = 'tam giác tù'
            giai_thich = 'có một góc lớn hơn $90^\\circ$'

        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (A) at (1.5,2.5);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ có số đo các góc $\\widehat{A}$, $\\widehat{B}$, $\\widehat{C}$ lần lượt tỉ lệ với $%s$; $%s$; $%s$. Tính số đo mỗi góc của tam giác $ABC$ và cho biết tam giác $ABC$ là tam giác gì (nhọn, vuông hay tù)?\\\n%s'
            % (r1, r2, r3, tikz)
        )

        loigiai = (
            'Xét tam giác $ABC$, theo định lí tổng ba góc trong một tam giác ta có:\\\n'
            '$\\widehat{A} + \\widehat{B} + \\widehat{C} = 180^\\circ$.\\\n'
            'Vì số đo các góc $\\widehat{A}$, $\\widehat{B}$, $\\widehat{C}$ lần lượt tỉ lệ với $%s$; $%s$; $%s$ nên ta có:\\\n'
            '$\\dfrac{\\widehat{A}}{%s} = \\dfrac{\\widehat{B}}{%s} = \\dfrac{\\widehat{C}}{%s}$.\\\n'
            'Áp dụng tính chất của dãy tỉ số bằng nhau, ta được:\\\n'
            '$\\dfrac{\\widehat{A}}{%s} = \\dfrac{\\widehat{B}}{%s} = \\dfrac{\\widehat{C}}{%s} = \\dfrac{\\widehat{A} + \\widehat{B} + \\widehat{C}}{%s + %s + %s} = \\dfrac{180^\\circ}{%s} = %s^\\circ$.\\\n'
            'Suy ra:\\\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            'Góc $\\widehat{A}$ & Góc $\\widehat{B}$ & Góc $\\widehat{C}$ \\\\\n'
            '\\hline\n'
            '$%s \\cdot %s^\\circ = %s^\\circ$ & $%s \\cdot %s^\\circ = %s^\\circ$ & $%s \\cdot %s^\\circ = %s^\\circ$ \\\\\n'
            '\\hline\n'
            '\\end{tabular}\\\n'
            'Vì %s nên tam giác $ABC$ là %s.'
            % (r1, r2, r3, r1, r2, r3, r1, r2, r3, r1, r2, r3, s, k,
               r1, k, A, r2, k, B, r3, k, C, giai_thich, loai)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) +
        '\n\\loigiai{\n' +
        str(loigiai) +
        '\n}\n'
        '\\end{ex}\n'
        '\\end{minipage}\n\n'
    )
    return content
