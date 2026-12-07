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

def bt_dang13_p4_b4_c4_hh7(self):
    # Dạng 13: Tính chất vuông góc bất biến khi M di chuyển trên tia phân giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        oa = random.randint(4, 9)
        goc = random.choice([40, 50, 60])

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (2.8,0);\n'
            '\\coordinate (D) at (4.2,0);\n'
            '\\coordinate (B) at (2.14,1.8);\n'
            '\\coordinate (C) at (3.21,2.7);\n'
            '\\coordinate (M) at (2.8,1.18);\n'
            '\\draw[line width=1pt] (O)--(5.5,0) node[below] {$x$};\n'
            '\\draw[line width=1pt] (O)--(4.2,3.52) node[above left] {$y$};\n'
            '\\draw[line width=1pt] (O)--(4.8,2.02) node[right] {$z$};\n'
            '\\draw[line width=1pt] (M)--(C) (M)--(D);\n'
            '\\draw[line width=1pt, dashed] (C)--(D);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[above left] {$C$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho góc nhọn $xOy$ cố định có số đo bằng $%s^\\circ$. Điểm $M$ di chuyển trên tia phân giác $Oz$ của góc $xOy$. '
            'Kẻ $MA \\perp Ox$ tại $A$ (biết tại thời điểm xét $OA = %s\\text{ cm}$), $MB \\perp Oy$ tại $B$. '
            'Đường thẳng $MA$ cắt tia $Oy$ tại $C$, đường thẳng $MB$ cắt tia $Ox$ tại $D$.\\* '
            'a) Chứng minh $\\Delta OAM = \\Delta OBM$ và $\\Delta MAC = \\Delta MBD$.\\* '
            'b) Chứng minh $OM \\perp CD$ với mọi vị trí của điểm $M$ trên tia $Oz$.'
            '%s'
            % (goc, oa, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác vuông} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta OAM$ và $\\Delta OBM$ & $\\widehat{OAM} = \\widehat{OBM} = 90^\\circ$; $OM$ chung; $\\widehat{AOM} = \\widehat{BOM}$ & Cạnh huyền -- góc nhọn \\\\ \n'
            '\\hline\n'
            '$\\Delta MAC$ và $\\Delta MBD$ & $\\widehat{MAC} = \\widehat{MBD} = 90^\\circ$; $MA = MB$; $\\widehat{AMC} = \\widehat{BMD}$ & Cạnh góc vuông -- góc nhọn kề \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta OAM$ (vuông tại $A$) và $\\Delta OBM$ (vuông tại $B$), có $OM$ là cạnh huyền chung và $\\widehat{AOM} = \\widehat{BOM}$ (vì $Oz$ là tia phân giác $\\widehat{xOy}$).\\* '
            'Vậy $\\Delta OAM = \\Delta OBM$ (cạnh huyền -- góc nhọn), suy ra $OA = OB = %s\\text{ cm}$ và $MA = MB$.\\* '
            'Xét hai tam giác vuông $\\Delta MAC$ (vuông tại $A$) và $\\Delta MBD$ (vuông tại $B$), có $MA = MB$ và $\\widehat{AMC} = \\widehat{BMD}$ (hai góc đối đỉnh).\\* '
            'Vậy $\\Delta MAC = \\Delta MBD$ (cạnh góc vuông -- góc nhọn kề).\n'
            '\\item Từ $\\Delta MAC = \\Delta MBD$, ta suy ra $AC = BD$ và $MC = MD$.\\* '
            'Ta có $OC = OB + BC$ và $OD = OA + AD$. Vì $OA = OB$ và $BC = AD$ nên $OC = OD$.\\* '
            'Gọi $H$ là giao điểm của $Oz$ và $CD$. Xét $\\Delta OCH$ và $\\Delta ODH$ có $OC = OD$, $\\widehat{COH} = \\widehat{DOH}$, $OH$ là cạnh chung.\\* '
            'Vậy $\\Delta OCH = \\Delta ODH$ (c.g.c), suy ra $\\widehat{OHC} = \\widehat{OHD} = 90^\\circ$.\\* '
            'Do đó $OM \\perp CD$ với mọi vị trí của điểm $M$ trên tia $Oz$.\n'
            '\\end{enumEX}'
            % (oa)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
