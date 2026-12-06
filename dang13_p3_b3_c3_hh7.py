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

def bt_dang13_p3_b3_c3_hh7(self):
    # Dạng 13: Bài toán tỉ số giữa hai góc trong cùng phía của hai đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cap_ti_so = random.choice([(1, 2), (1, 3), (1, 4), (2, 3), (2, 7), (4, 5), (5, 7)])
        m, n = cap_ti_so
        tong_phan = m + n
        mot_phan = 180 // tong_phan
        g_nho = m * mot_phan
        g_lon = n * mot_phan
        kq_str = str(g_lon)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (a1) at (0,2.5);\n'
            '\\coordinate (a2) at (6,2.5);\n'
            '\\coordinate (b1) at (0,0.5);\n'
            '\\coordinate (b2) at (6,0.5);\n'
            '\\coordinate (c1) at (1.8,0);\n'
            '\\coordinate (c2) at (4.2,3.1);\n'
            '\\coordinate (A) at (intersection of a1--a2 and c1--c2);\n'
            '\\coordinate (B) at (intersection of b1--b2 and c1--c2);\n'
            '\\draw[line width=1pt] (a1)--(a2) (b1)--(b2) (c1)--(c2);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\node[above] at (0.3,2.5) {$a$};\n'
            '\\node[below] at (0.3,0.5) {$b$};\n'
            '\\node[right] at (4.2,3.0) {$c$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hai đường thẳng $a // b$. Một đường thẳng $c$ cắt $a$ tại $A$ và cắt $b$ tại $B$ '
            'tạo thành hai góc trong cùng phía có tỉ số là $%s : %s$. '
            'Tính số đo góc lớn hơn trong hai góc đó (đơn vị: độ).\\\\'
            '%s'
            % (m, n, hinh_ve)
        )

        loigiai = (
            'Gọi số đo hai góc trong cùng phía tạo bởi đường thẳng $c$ với hai đường thẳng song song $a$ và $b$ lần lượt là $\\widehat{A_1}$ và $\\widehat{B_1}$ ($\\widehat{A_1} < \\widehat{B_1}$).\\\\'
            'Vì $a // b$ nên góc đồng vị của $\\widehat{A_1}$ bằng $\\widehat{A_1}$ và kề bù với $\\widehat{B_1}$, do đó $\\widehat{A_1} + \\widehat{B_1} = 180^\\circ$.\\\\'
            'Theo đề bài, tỉ số hai góc là $%s : %s$ nên ta có $\\dfrac{\\widehat{A_1}}{%s} = \\dfrac{\\widehat{B_1}}{%s}$.\\\\'
            'Áp dụng tính chất dãy tỉ số bằng nhau, ta được:\\\\'
            '$\\dfrac{\\widehat{A_1}}{%s} = \\dfrac{\\widehat{B_1}}{%s} = \\dfrac{\\widehat{A_1} + \\widehat{B_1}}{%s + %s} = \\dfrac{180^\\circ}{%s} = %s^\\circ$.\\\\'
            'Suy ra $\\widehat{B_1} = %s \\cdot %s^\\circ = %s^\\circ$.\\\\'
            'Vậy số đo góc lớn hơn trong hai góc đó bằng $%s^\\circ$.'
            % (m, n, m, n, m, n, m, n, tong_phan, mot_phan, n, mot_phan, kq_str, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
