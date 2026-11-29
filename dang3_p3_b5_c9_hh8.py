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


def bt_dang3_p3_b5_c9_hh8(self):
    # Dạng 3: Tìm chu vi tam giác qua phép đồng dạng phối cảnh tâm O
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        k = random.randint(2, 5)
        oa_phay = Decimal(random.randint(2, 6)) + Decimal('0.5')
        oa = oa_phay * k
        aa_phay = oa - oa_phay
        cv_nho = random.randint(12, 30)
        cv_lon = cv_nho * k
        
        oa_phay_str = str(oa_phay).replace('.', ',')
        aa_phay_str = str(aa_phay).replace('.', ',')
        oa_str = str(oa).replace('.', ',')
        
        hinhve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,1.2);\n'
            '\\coordinate (A1) at (2.2,2.2);\n'
            '\\coordinate (B1) at (1.8,0.6);\n'
            '\\coordinate (C1) at (2.8,0.8);\n'
            '\\coordinate (A) at ($(O)!2.3!(A1)$);\n'
            '\\coordinate (B) at ($(O)!2.3!(B1)$);\n'
            '\\coordinate (C) at ($(O)!2.3!(C1)$);\n'
            '\\draw[line width=1pt] (A1)--(B1)--(C1)--cycle (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt, dashed] (O)--(A) (O)--(B) (O)--(C);\n'
            '\\fill (O) circle (1pt) node[left] {$O$};\n'
            '\\fill (A1) circle (1pt) node[above] {$A\'$};\n'
            '\\fill (B1) circle (1pt) node[below] {$B\'$};\n'
            '\\fill (C1) circle (1pt) node[below right] {$C\'$};\n'
            '\\fill (A) circle (1pt) node[above right] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho hai tam giác đồng dạng phối cảnh $\\triangle A\'B\'C\'$ và $\\triangle ABC$ với tâm phối cảnh $O$ (điểm $A\'$ nằm giữa $O$ và $A$). Biết $OA\' = %s\\text{ cm}$, $A\'A = %s\\text{ cm}$ và chu vi tam giác $A\'B\'C\'$ bằng $%s\\text{ cm}$. Tính chu vi tam giác $ABC$ (đơn vị: cm).%s'''
            % (oa_phay_str, aa_phay_str, cv_nho, hinhve)
        )
        
        loigiai = (
            '''Vì điểm $A\'$ nằm giữa $O$ và $A$ nên $OA = OA\' + A\'A = %s + %s = %s\\text{ (cm)}$.\\
Tam giác $ABC$ đồng dạng phối cảnh với tam giác $A\'B\'C\'$ tâm $O$ theo tỉ số đồng dạng là:\\
$k = \\dfrac{OA}{OA\'} = \\dfrac{%s}{%s} = %s$.\\
Tỉ số chu vi của hai tam giác đồng dạng bằng tỉ số đồng dạng nên $\\dfrac{C_{ABC}}{C_{A\'B\'C\'}} = k = %s$.\\
Vậy chu vi của tam giác $ABC$ là $C_{ABC} = %s \\cdot %s = %s\\text{ (cm)}$.'''
            % (oa_phay_str, aa_phay_str, oa_str, oa_str, oa_phay_str, k, k, k, cv_nho, cv_lon)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % str(cv_lon)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
