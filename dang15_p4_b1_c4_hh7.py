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

def bt_dang15_p4_b1_c4_hh7(self):
    # Dạng 15: Vận dụng định lí tổng ba góc trong tam giác để chứng minh tổng bốn góc của tứ giác bằng 360 độ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        quad = random.choice([('A', 'B', 'C', 'D'), ('M', 'N', 'P', 'Q')])
        v1, v2, v3, v4 = quad

        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0.6,2.4);\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.2,0);\n'
            '\\coordinate (D) at (3.4,2.8);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt, dashed] (A)--(C);\n'
            '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
            '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
            '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (v1, v2, v3, v4)
        )

        noidungcauhoi = (
            'Cho tứ giác $%s%s%s%s$ (không có hai cạnh nào cắt nhau). Bằng cách nối đường chéo $%s%s$, hãy vận dụng định lí tổng ba góc trong một tam giác để chứng minh tổng số đo bốn góc trong của tứ giác $%s%s%s%s$ luôn bằng $360^\\circ$.\\\n%s'
            % (v1, v2, v3, v4, v1, v3, v1, v2, v3, v4, tikz)
        )

        loigiai = (
            'Nối đường chéo $%s%s$, ta chia tứ giác $%s%s%s%s$ thành hai tam giác là tam giác $%s%s%s$ và tam giác $%s%s%s$.\\\n'
            '- Xét tam giác $%s%s%s$, theo định lí tổng ba góc trong một tam giác ta có:\\\n'
            '$\\widehat{%s%s%s} + \\widehat{%s} + \\widehat{%s%s%s} = 180^\\circ$ (1).\\\n'
            '- Xét tam giác $%s%s%s$, theo định lí tổng ba góc trong một tam giác ta có:\\\n'
            '$\\widehat{%s%s%s} + \\widehat{%s} + \\widehat{%s%s%s} = 180^\\circ$ (2).\\\n'
            'Cộng vế theo vế của (1) và (2), ta được:\\\n'
            '$(\\widehat{%s%s%s} + \\widehat{%s%s%s}) + \\widehat{%s} + (\\widehat{%s%s%s} + \\widehat{%s%s%s}) + \\widehat{%s} = 180^\\circ + 180^\\circ = 360^\\circ$.\\\n'
            'Hay $\\widehat{%s%s%s} + \\widehat{%s} + \\widehat{%s%s%s} + \\widehat{%s} = 360^\\circ$.\\\n'
            'Vậy tổng số đo bốn góc trong của tứ giác $%s%s%s%s$ luôn bằng $360^\\circ$ (điều phải chứng minh).'
            % (v1, v3, v1, v2, v3, v4, v1, v2, v3, v1, v3, v4,
               v1, v2, v3,
               v2, v1, v3, v2, v1, v3, v2,
               v1, v3, v4,
               v4, v1, v3, v4, v1, v3, v4,
               v2, v1, v3, v4, v1, v3, v2, v1, v3, v2, v1, v3, v4, v4,
               v2, v1, v4, v2, v2, v3, v4, v4,
               v1, v2, v3, v4)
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
