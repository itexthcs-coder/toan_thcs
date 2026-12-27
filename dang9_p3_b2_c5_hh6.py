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

def bt_dang9_p3_b2_c5_hh6(self):
    # Dạng 9: Tìm diện tích tứ giác đối xứng tâm O từ 3 đỉnh A, B, C trên lưới ô vuông (TikZ)
    k_x2 = random.choice([1, 2, 3, 4, 5, 6, 8, 10])  # 0.5, 1, 1.5, 2, 2.5, 3, 4, 5
    # A(-4,0), B(-1,2), C(4,0) -> D(1,-2).
    # S_ABC = 0.5 * 8k * 2k = 8*k^2 -> S_ABCD = 16*k^2 = 4*(k_x2)^2 (luon nguyen!)
    # Neu k_x2 = 1 -> S = 4; k_x2 = 2 -> S = 16; ... k_x2 = 10 -> S = 400
    k_dec = Decimal(k_x2) / Decimal(2)
    def fmt(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    k_str = fmt(k_dec)
    ac_dec = Decimal(8) * k_dec
    h_dec = Decimal(2) * k_dec
    s_abc_dec = Decimal(8) * k_dec * k_dec
    area_abcd = 4 * k_x2 * k_x2
    kq_str = str(area_abcd)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.58, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1cm, gray!40, very thin] (-5,-3) grid (5,3);\n'
        '\\draw[line width=0.8pt, dashed] (-5,0)--(5,0) (0,-3)--(0,3);\n'
        '\\draw[line width=1.1pt] (-4,0)--(-1,2)--(4,0);\n'
        '\\fill (0,0) circle (1.3pt) node[below right] {$O$};\n'
        '\\fill (-4,0) circle (1.4pt) node[above left] {$A$};\n'
        '\\fill (-1,2) circle (1.4pt) node[above] {$B$};\n'
        '\\fill (4,0) circle (1.4pt) node[above right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Trên lưới ô vuông có mỗi ô vuông cạnh bằng $%s\\text{ cm}$, cho ba điểm $A, B, C$ và trung điểm $O$ của đoạn thẳng $AC$ (như hình vẽ). Gọi $D$ là điểm đối xứng với $B$ qua tâm $O$ sao cho tứ giác $ABCD$ nhận $O$ làm tâm đối xứng. Diện tích của tứ giác $ABCD$ bằng bao nhiêu xăng-ti-mét vuông?\n%s'
        % (k_str, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Tam giác $ABC$ có cạnh đáy $AC = 8 \\cdot %s = %s\\text{ (cm)}$ và chiều cao hạ từ $B$ xuống $AC$ bằng $2 \\cdot %s = %s\\text{ (cm)}$.\\\\'
        'Diện tích tam giác $ABC$ là: $S_{\\triangle ABC} = \\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Khi quay hình bình hành $ABCD$ một nửa vòng quanh tâm đối xứng $O$, tam giác $ABC$ chồng khít lên tam giác $CDA$, nên $S_{\\triangle CDA} = S_{\\triangle ABC} = %s\\text{ cm}^2$.\\\\'
        'Vậy diện tích tứ giác $ABCD$ là: $2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (k_str, fmt(ac_dec), k_str, fmt(h_dec), fmt(ac_dec), fmt(h_dec), fmt(s_abc_dec), fmt(s_abc_dec), fmt(s_abc_dec), kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
