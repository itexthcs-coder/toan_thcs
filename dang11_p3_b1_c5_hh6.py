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

def bt_dang11_p3_b1_c5_hh6(self):
    # Dạng 11: Ghép hai hình thang cân đối xứng qua đáy lớn thành lục giác đối xứng (TikZ)
    a = random.choice([4, 5, 6, 7, 8])
    b = a + random.choice([4, 6])
    c = random.choice([3, 4, 5, 6])
    # Moi hinh thang can co chu vi a + b + 2c; ghep theo day lon b -> chu vi luc giac la 2a + 4c
    cv_ghep = 2 * a + 4 * c
    cv_2htc = 2 * (a + b + 2 * c)
    hoi = random.choice(['cv', 'hieu'])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-1.2,1.6);\n'
        '\\coordinate (B) at (1.2,1.6);\n'
        '\\coordinate (C) at (2.4,0);\n'
        '\\coordinate (E) at (1.2,-1.6);\n'
        '\\coordinate (F) at (-1.2,-1.6);\n'
        '\\coordinate (D) at (-2.4,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(E)--(F)--(D)--cycle;\n'
        '\\draw[line width=0.9pt, dashed] (D)--(C);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[left] {$D$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$};\n'
        '\\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    if hoi == 'cv':
        kq_str = str(cv_ghep)
        cau_hoi = 'Chu vi của hình lục giác $ABCEFD$ nhận được bằng bao nhiêu xăng-ti-mét?'
        loigiai = (
            'Do ghép đối xứng hai hình thang cân bằng nhau qua cạnh đáy lớn $CD$ nên:\\\\'
            '$AB = FE = %s\\text{ cm}$ và $AD = BC = CE = DF = %s\\text{ cm}$.\\\\'
            'Chu vi hình lục giác $ABCEFD$ là: $2 \\cdot %s + 4 \\cdot %s = %s\\text{ (cm)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (a, c, a, c, kq_str, kq_str)
        )
    else:
        kq_str = str(2 * b)
        cau_hoi = 'Tổng chu vi của hai hình thang cân rời ban đầu lớn hơn chu vi hình lục giác $ABCEFD$ ghép được bao nhiêu xăng-ti-mét?'
        loigiai = (
            'Chu vi mỗi hình thang cân ban đầu là: $%s + %s + 2 \\cdot %s = %s\\text{ (cm)}$, tổng chu vi hai hình rời là $%s\\text{ cm}$.\\\\'
            'Khi ghép chung đáy lớn $CD = %s\\text{ cm}$, phần cạnh chung bị ẩn đi đúng $2$ lần độ dài đáy lớn, nên hiệu chu vi là $2 \\cdot %s = %s\\text{ (cm)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (a, b, c, a + b + 2 * c, cv_2htc, b, b, kq_str, kq_str)
        )

    noidungcauhoi = (
        'Ghép khít hai hình thang cân bằng nhau $ABCD$ và $FECD$ dọc theo cạnh đáy lớn $CD$ để tạo thành hình lục giác $ABCEFD$ có hai trục đối xứng (như hình vẽ). Biết mỗi hình thang cân có đáy nhỏ dài $%s\\text{ cm}$, đáy lớn dài $%s\\text{ cm}$ và cạnh bên dài $%s\\text{ cm}$. %s\n%s'
        % (a, b, c, cau_hoi, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
