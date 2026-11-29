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


def bt_dang4_p3_b5_c9_hh8(self):
    # Dạng 4: Tính độ dài đoạn thẳng trên cạnh hình bình hành qua tam giác đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        be = random.randint(3, 8)
        k = random.randint(2, 4)
        ab = be * k
        ae = ab + be
        bf = random.randint(3, 9)
        ad = bf * (k + 1)
        
        hinhve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (3.6,0);\n'
            '\\coordinate (E) at (5.4,0);\n'
            '\\coordinate (D) at (1.2,2.6);\n'
            '\\coordinate (C) at (4.8,2.6);\n'
            '\\coordinate (F) at (intersection of E--D and B--C);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (B)--(E)--(D);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (E) circle (1pt) node[below right] {$E$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (F) circle (1pt) node[above right] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho hình bình hành $ABCD$ có $AD = %s\\text{ cm}$, $AB = %s\\text{ cm}$. Trên tia đối của tia $BA$ lấy điểm $E$ sao cho $BE = %s\\text{ cm}$. Tia $ED$ cắt cạnh $BC$ tại $F$. Tính độ dài đoạn thẳng $BF$ (đơn vị: cm).%s'''
            % (ad, ab, be, hinhve)
        )
        
        loigiai = (
            '''Vì điểm $E$ nằm trên tia đối của tia $BA$ nên $AE = AB + BE = %s + %s = %s\\text{ (cm)}$.\\
Do $ABCD$ là hình bình hành nên $BC // AD$, suy ra $BF // AD$.\\
Xét tam giác $EAD$ có $BF // AD$ nên $\\triangle EBF \\backsim \\triangle EAD$.\\
Từ đó ta có tỉ số đồng dạng $\\dfrac{BF}{AD} = \\dfrac{BE}{AE} = \\dfrac{%s}{%s} = \\dfrac{1}{%s}$.\\
Vậy độ dài đoạn thẳng $BF$ là $BF = \\dfrac{AD}{%s} = \\dfrac{%s}{%s} = %s\\text{ (cm)}$.'''
            % (ab, be, ae, be, ae, k + 1, k + 1, ad, k + 1, bf)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % str(bf)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
