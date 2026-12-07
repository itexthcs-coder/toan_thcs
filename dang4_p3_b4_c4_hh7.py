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

def bt_dang4_p3_b4_c4_hh7(self):
    # Dạng 4: Tam giác vuông đan xen, trừ đoạn thẳng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab_val = random.choice([5, 6, 7, 8])
        ac_val = random.choice([9, 10, 11, 12, 13])
        eb_val = random.choice([2.5, 3.2, 3.5, 4.2, 4.5])
        ae_val = round(ac_val - eb_val, 2)
        
        eb_str = fmt_num(eb_val)
        ae_str = fmt_num(ae_val)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (A) at (1.5,2.29);\n'
            '\\coordinate (D) at (3.5,2.29);\n'
            '\\coordinate (E) at (2.5,1.43);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D) (A)--(C) (B)--(D);\n'
            '\\draw[line width=1pt] (1.37,2.08)--(1.58,1.95)--(1.71,2.16);\n'
            '\\draw[line width=1pt] (3.63,2.08)--(3.42,1.95)--(3.29,2.16);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (E) circle (1pt) node[above] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            'Cho hình vẽ biết $AB = CD = %s\\text{ cm}$ và $\\widehat{BAC} = \\widehat{BDC} = 90^\\circ$. '
            'Gọi $E$ là giao điểm của $AC$ và $BD$. Biết $AC = %s\\text{ cm}$ và $EB = %s\\text{ cm}$. '
            'Tính độ dài đoạn thẳng $AE$ (đơn vị: $\\text{cm}$).\n%s'
            % (ab_val, ac_val, eb_str, tikz)
        )
        
        loigiai = (
            'Xét hai tam giác vuông $\\triangle ABC$ (vuông tại $A$) và $\\triangle DCB$ (vuông tại $D$) có:\\\\\n'
            '\\begin{tabular}{|l|l|}\n'
            '\\hline\n'
            'Cạnh huyền & $BC$ là cạnh chung \\\\\n'
            '\\hline\n'
            'Cạnh góc vuông & $AB = CD = %s\\text{ cm}$ \\\\\n'
            '\\hline\n'
            '\\end{tabular}\\\\\n'
            'Do đó $\\triangle ABC = \\triangle DCB$ (cạnh huyền - cạnh góc vuông), suy ra $\\widehat{ACB} = \\widehat{DBC}$ (hai góc tương ứng).\\\\\n'
            'Lại có $\\widehat{ABE} = 90^\\circ - \\widehat{DBC}$ và $\\widehat{DCE} = 90^\\circ - \\widehat{ACB}$ nên $\\widehat{ABE} = \\widehat{DCE}$.\\\\\n'
            'Xét hai tam giác vuông $\\triangle ABE$ (vuông tại $A$) và $\\triangle DCE$ (vuông tại $D$) có $AB = CD = %s\\text{ cm}$ và $\\widehat{ABE} = \\widehat{DCE}$.\\\\\n'
            'Suy ra $\\triangle ABE = \\triangle DCE$ (cạnh góc vuông - góc nhọn kề), do đó $EC = EB = %s\\text{ cm}$ (hai cạnh tương ứng).\\\\\n'
            'Vì điểm $E$ nằm giữa $A$ và $C$ nên $AE = AC - EC = %s - %s = %s\\text{ cm}$.'
            % (ab_val, ab_val, eb_str, ac_val, eb_str, ae_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % ae_str
        
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
