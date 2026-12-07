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

def fmt_num(val):
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return str(int(val))
    d = Decimal(str(val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang11_p3_b4_c4_hh7(self):
    # Dạng 11: Giao điểm hai tia phân giác góc ngoài (cạnh huyền - góc nhọn và cạnh huyền - cạnh góc vuông)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_bac = random.choice([50, 60, 64, 70, 76, 80, 84, 88])
        goc_iak = goc_bac // 2
        goc_aih = 90 - goc_iak
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (2.2,1.3);\n'
            '\\coordinate (C) at (2.4,-1.0);\n'
            '\\coordinate (X) at (4.4,2.6);\n'
            '\\coordinate (Y) at (4.8,-2.0);\n'
            '\\coordinate (I) at (4.3,0.15);\n'
            '\\coordinate (H) at (3.65,2.15);\n'
            '\\coordinate (K) at (3.85,-1.6);\n'
            '\\coordinate (M) at (2.31,0.1);\n'
            '\\draw[line width=1pt] (A)--(X) (A)--(Y) (B)--(C) (B)--(I) (C)--(I) (A)--(I);\n'
            '\\draw[line width=1pt, dashed] (I)--(H) (I)--(K) (I)--(M);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below left] {$C$};\n'
            '\\fill (I) circle (1pt) node[right] {$I$};\n'
            '\\fill (H) circle (1pt) node[above] {$H$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\fill (M) circle (1pt) node[left] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            'Cho tam giác $ABC$ có $\\widehat{BAC} = %s^\\circ$. Hai tia phân giác của hai góc ngoài tại đỉnh $B$ và đỉnh $C$ cắt nhau tại $I$. '
            'Kẻ $IH$ vuông góc với đường thẳng $AB$ tại $H$, $IK$ vuông góc với đường thẳng $AC$ tại $K$. '
            'Tính số đo góc $\\widehat{AIH}$ (đơn vị: độ).\n%s'
            % (goc_bac, tikz)
        )
        
        loigiai = (
            'Kẻ $IM \\perp BC$ tại $M$.\\\\\n'
            '\\begin{tabular}{|l|l|l|}\n'
            '\\hline\n'
            'Cặp tam giác vuông & Trường hợp bằng nhau & Hệ quả cạnh tương ứng \\\\\n'
            '\\hline\n'
            '$\\triangle BHI = \\triangle BMI$ & Cạnh huyền - góc nhọn ($BI$ chung, $\\widehat{HBI} = \\widehat{MBI}$) & $IH = IM$ \\\\\n'
            '\\hline\n'
            '$\\triangle CKI = \\triangle CMI$ & Cạnh huyền - góc nhọn ($CI$ chung, $\\widehat{KCI} = \\widehat{MCI}$) & $IK = IM$ \\\\\n'
            '\\hline\n'
            '$\\triangle AIH = \\triangle AIK$ & Cạnh huyền - cạnh góc vuông ($AI$ chung, $IH = IK$) & $\\widehat{HAI} = \\widehat{KAI}$ \\\\\n'
            '\\hline\n'
            '\\end{tabular}\\\\\n'
            'Do đó $\\widehat{HAI} = \\widehat{KAI} = \\dfrac{\\widehat{BAC}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\\n'
            'Trong tam giác vuông $AIH$ vuông tại $H$, ta có: $\\widehat{AIH} = 90^\\circ - \\widehat{HAI} = 90^\\circ - %s^\\circ = %s^\\circ$.'
            % (goc_bac, goc_iak, goc_iak, goc_aih)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % goc_aih
        
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
