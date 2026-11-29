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


def bt_dang16_p4_b5_c9_hh8(self):
    # Dạng 16: Đo bề rộng con sông (Thực tế)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cd = random.choice([5, 6, 8])
        k_r = random.choice([3, 4, 5])
        bc = cd * k_r
        be = random.choice([12, 15, 18])
        ab = be * k_r

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (3.6,0);\n'
            '\\coordinate (D) at (4.8,0);\n'
            '\\coordinate (A) at (0,3);\n'
            '\\coordinate (E) at (4.8,-1);\n'
            '\\draw[line width=1pt] (A)--(B)--(D)--(E)--cycle;\n'
            '\\draw[line width=1pt, dashed] (-0.8,2.6)--(5.6,2.6) (-0.8,0.4)--(5.6,0.4);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[right] {$D$};\n'
            '\\fill (E) circle (1pt) node[below right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Để đo bề rộng $AB$ của một khúc sông (với $A$ là một gốc cây bên kia bờ sông, $B$ là điểm đứng bên này bờ), '
            'một nhóm học sinh cắm các cọc tiêu tại $B, C, D, E$ bên này bờ sông sao cho: $B, C, D$ thẳng hàng và vuông góc với $AB$; '
            '$DE \\perp BD$ tại $D$; và ba điểm $A, C, E$ thẳng hàng. Đo đạc thực tế cho thấy $BC = %s\\text{ m}$, $CD = %s\\text{ m}$ và $DE = %s\\text{ m}$. '
            'Hãy tính bề rộng $AB$ của khúc sông đó.\n%s'
            % (bc, cd, be, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta ABC$ (vuông tại $B$) và $\\Delta EDC$ (vuông tại $D$), ta có:\\\n'
            '$\\widehat{ACB} = \\widehat{ECD}$ (hai góc đối đỉnh).\\\n'
            'Do đó $\\Delta ABC \\backsim \\Delta EDC$ (một cặp góc nhọn bằng nhau).\n'
            '\\item Từ hai tam giác đồng dạng trên, ta suy ra tỉ số các cạnh tương ứng:\\\n'
            '$\\frac{AB}{ED} = \\frac{BC}{DC} \\Rightarrow AB = \\frac{BC \\cdot ED}{DC}$.\\\n'
            'Thay số: $AB = \\frac{%s \\cdot %s}{%s} = %s\\text{ m}$.\\\n'
            'Vậy bề rộng của khúc sông đó là $%s\\text{ m}$.\n'
            '\\end{enumEX}'
            % (bc, be, cd, ab, ab)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
