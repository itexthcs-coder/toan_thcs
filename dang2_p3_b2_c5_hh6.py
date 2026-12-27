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

def bt_dang2_p3_b2_c5_hh6(self):
    # Dạng 2: Tìm diện tích hình thoi qua tổng và hiệu hai nửa đường chéo từ tâm đối xứng O (TikZ)
    ten = random.choice(['ABCD', 'MNPQ'])
    d0, d1, d2, d3 = ten[0], ten[1], ten[2], ten[3]
    m = random.choice([5, 6, 7, 8, 9, 10, 11])
    n = random.choice([2, 3, 4, 5])
    while m <= n:
        m += 3
    s0 = m + n
    h0 = m - n
    area = 2 * m * n
    kq_str = str(area)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (%s) at (0,1.6);\n'
        '\\coordinate (%s) at (2.4,0);\n'
        '\\coordinate (%s) at (0,-1.6);\n'
        '\\coordinate (%s) at (-2.4,0);\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (%s)--(%s)--(%s)--(%s)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (%s)--(%s) (%s)--(%s);\n'
        '\\fill (O) circle (1.2pt) node[above right] {$O$};\n'
        '\\fill (%s) circle (1pt) node[above] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (d0, d1, d2, d3, d0, d1, d2, d3, d0, d2, d1, d3, d0, d0, d1, d1, d2, d2, d3, d3)
    )

    noidungcauhoi = (
        'Cho hình thoi $%s$ có tâm đối xứng $O$ là giao điểm của hai đường chéo $%s%s$ và $%s%s$ (như hình vẽ). Biết tổng độ dài $O%s + O%s = %s\\text{ cm}$ và hiệu $O%s - O%s = %s\\text{ cm}$. Diện tích hình thoi $%s$ bằng bao nhiêu xăng-ti-mét vuông?\n%s'
        % (ten, d0, d2, d1, d3, d1, d0, s0, d1, d0, h0, ten, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Theo bài toán tìm hai số khi biết tổng và hiệu:\\\\'
        '$O%s = \\dfrac{%s + %s}{2} = %s\\text{ (cm)}$ và $O%s = \\dfrac{%s - %s}{2} = %s\\text{ (cm)}$.\\\\'
        'Vì $O$ là tâm đối xứng của hình thoi $%s$ nên $O$ là trung điểm của hai đường chéo, suy ra:\\\\'
        '$%s%s = 2 \\cdot %s = %s\\text{ (cm)}$ và $%s%s = 2 \\cdot %s = %s\\text{ (cm)}$.\\\\'
        'Diện tích hình thoi $%s$ là: $\\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (d1, s0, h0, m, d0, s0, h0, n, ten, d1, d3, m, 2 * m, d0, d2, n, 2 * n, ten, 2 * m, 2 * n, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
