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


def bt_dang2_p3_b5_c9_hh8(self):
    # Dạng 2: Tính diện tích phần hình thang tạo bởi đường thẳng song song đáy tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        p = random.randint(2, 4)
        q = random.randint(1, 3)
        tong = p + q
        s_abc = (tong ** 2) * random.randint(2, 5)
        s_ade = (p ** 2) * (s_abc // (tong ** 2))
        s_bdec = s_abc - s_ade
        
        hinhve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (A) at (1.8,3.2);\n'
            '\\coordinate (D) at ($(A)!0.65!(B)$);\n'
            '\\coordinate (E) at ($(A)!0.65!(C)$);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(E);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[left] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho tam giác $ABC$ có diện tích bằng $%s\\text{ cm}^2$. Trên cạnh $AB$ lấy điểm $D$ sao cho $AD = %s DB$, trên cạnh $AC$ lấy điểm $E$ sao cho $AE = %s EC$. Tính diện tích tứ giác $BDEC$ (đơn vị: $\\text{cm}^2$).%s'''
            % (s_abc, p, p, hinhve)
        )
        if q != 1:
            noidungcauhoi = (
                '''Cho tam giác $ABC$ có diện tích bằng $%s\\text{ cm}^2$. Trên cạnh $AB$ lấy điểm $D$ sao cho $\\dfrac{AD}{DB} = \\dfrac{%s}{%s}$, trên cạnh $AC$ lấy điểm $E$ sao cho $\\dfrac{AE}{EC} = \\dfrac{%s}{%s}$. Tính diện tích tứ giác $BDEC$ (đơn vị: $\\text{cm}^2$).%s'''
                % (s_abc, p, q, p, q, hinhve)
            )
        
        loigiai = (
            '''Ta có $\\dfrac{AD}{DB} = \\dfrac{AE}{EC} = \\dfrac{%s}{%s}$ nên theo định lí Thalès đảo suy ra $DE // BC$ và $\\dfrac{AD}{AB} = \\dfrac{%s}{%s + %s} = \\dfrac{%s}{%s}$.\\
Xét tam giác $ADE$ và tam giác $ABC$ có $DE // BC$ nên $\\triangle ADE \\backsim \\triangle ABC$ theo tỉ số đồng dạng $k = \\dfrac{AD}{AB} = \\dfrac{%s}{%s}$.\\
Tỉ số diện tích của hai tam giác đồng dạng bằng bình phương tỉ số đồng dạng nên $\\dfrac{S_{ADE}}{S_{ABC}} = k^2 = \\left(\\dfrac{%s}{%s}\\right)^2 = \\dfrac{%s}{%s}$.\\
Suy ra diện tích tam giác $ADE$ là $S_{ADE} = \\dfrac{%s}{%s} \\cdot %s = %s\\text{ (cm}^2)$.\\
Vậy diện tích tứ giác $BDEC$ là $S_{BDEC} = S_{ABC} - S_{ADE} = %s - %s = %s\\text{ (cm}^2)$.'''
            % (p, q, p, p, q, p, tong, p, tong, p, tong, p**2, tong**2, p**2, tong**2, s_abc, s_ade, s_abc, s_ade, s_bdec)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % str(s_bdec)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
