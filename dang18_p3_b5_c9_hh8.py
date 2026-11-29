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


def bt_dang18_p3_b5_c9_hh8(self):
    # Dạng 18: Ứng dụng thực tế - Tính diện tích thực tế từ bản đồ tỉ lệ xích
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        mau_ti_le = random.choice([200, 400, 500, 1000])
        # Diện tích thực tế (m^2) = s_bv (cm^2) * (mau_ti_le^2) / 10000
        he_so = (mau_ti_le ** 2) // 10000
        s_bv = random.randint(12, 45)
        s_tt = s_bv * he_so
        
        hinhve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (1.5,0);\n'
            '\\coordinate (C) at (0.6,1.1);\n'
            '\\coordinate (A1) at (2.8,0);\n'
            '\\coordinate (B1) at (5.8,0);\n'
            '\\coordinate (C1) at (4.0,2.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A1)--(B1)--(C1)--cycle;\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above] {$C$};\n'
            '\\fill (A1) circle (1pt) node[below left] {$A\'$};\n'
            '\\fill (B1) circle (1pt) node[below right] {$B\'$};\n'
            '\\fill (C1) circle (1pt) node[above] {$C\'$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Trên một bản vẽ quy hoạch khu đô thị có tỉ lệ xích $1 : %s$, một công viên hình tam giác có diện tích trên bản vẽ là $%s\\text{ cm}^2$. Hỏi trong thực tế, diện tích của công viên đó là bao nhiêu mét vuông?%s'''
            % (mau_ti_le, s_bv, hinhve)
        )
        
        loigiai = (
            '''Hình tam giác công viên trên bản vẽ $\\triangle ABC$ đồng dạng với hình tam giác công viên trong thực tế $\\triangle A\'B\'C\'$ theo tỉ số đồng dạng $k = \\dfrac{1}{%s}$.\\
Vì tỉ số diện tích của hai tam giác đồng dạng bằng bình phương tỉ số đồng dạng nên:\\
$\\dfrac{S_{\\text{bản vẽ}}}{S_{\\text{thực tế}}} = k^2 = \\left(\\dfrac{1}{%s}\\right)^2 = \\dfrac{1}{%s}$.\\
Suy ra diện tích thực tế của công viên là:\\
$S_{\\text{thực tế}} = %s \\cdot %s = %s\\text{ (cm}^2) = %s\\text{ (m}^2)$.'''
            % (mau_ti_le, mau_ti_le, mau_ti_le**2, s_bv, mau_ti_le**2, s_bv * (mau_ti_le**2), s_tt)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % str(s_tt)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
