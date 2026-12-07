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

def bt_dang8_p3_b4_c4_hh7(self):
    # Dạng 8: Hai tam giác vuông ghép chung đỉnh vuông của tam giác vuông cân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bh_val = random.choice([2.8, 3.2, 3.5, 3.8, 4.2, 4.5])
        ck_val = random.choice([5.2, 5.6, 6.2, 6.5, 6.8, 7.4])
        hk_val = round(bh_val + ck_val, 2)
        
        bh_str = fmt_num(bh_val)
        ck_str = fmt_num(ck_val)
        hk_str = fmt_num(hk_val)
        
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (A) at (2.8,0);\n'
            '\\coordinate (K) at (4.5,0);\n'
            '\\coordinate (B) at (0,1.7);\n'
            '\\coordinate (C) at (4.5,2.8);\n'
            '\\draw[line width=1pt] (-0.8,0)--(5.3,0) node[below] {$y$};\n'
            '\\node[below] at (-0.8,0) {$x$};\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(H) (C)--(K);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\draw[line width=1pt] (4.5,0.25)--(4.25,0.25)--(4.25,0);\n'
            '\\draw[line width=1pt] (2.6,0.12)--(2.72,0.32)--(2.92,0.2);\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[above] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            'Cho tam giác $ABC$ vuông cân tại $A$. Qua $A$ kẻ đường thẳng $xy$ không cắt đoạn thẳng $BC$. '
            'Kẻ $BH \\perp xy$ tại $H$ và $CK \\perp xy$ tại $K$. Biết $BH = %s\\text{ cm}$ và $CK = %s\\text{ cm}$. '
            'Tính độ dài đoạn thẳng $HK$ (đơn vị: $\\text{cm}$).\n%s'
            % (bh_str, ck_str, tikz)
        )
        
        loigiai = (
            'Vì $\\triangle ABC$ vuông cân tại $A$ nên $AB = AC$ và $\\widehat{BAC} = 90^\\circ$.\\\\\n'
            'Ta có $\\widehat{HAB} + \\widehat{BAC} + \\widehat{KAC} = 180^\\circ \\Rightarrow \\widehat{HAB} + \\widehat{KAC} = 90^\\circ$.\\\\\n'
            'Mặt khác, trong tam giác vuông $ACK$ vuông tại $K$ thì $\\widehat{KCA} + \\widehat{KAC} = 90^\\circ$, suy ra $\\widehat{HAB} = \\widehat{KCA}$.\\\\\n'
            'Xét hai tam giác vuông $\\triangle AHB$ (vuông tại $H$) và $\\triangle CKA$ (vuông tại $K$) có:\\\\\n'
            '\\begin{tabular}{|l|l|}\n'
            '\\hline\n'
            'Cạnh huyền & $AB = CA$ ($\\triangle ABC$ vuông cân tại $A$) \\\\\n'
            '\\hline\n'
            'Góc nhọn & $\\widehat{HAB} = \\widehat{KCA}$ (cùng phụ với $\\widehat{KAC}$) \\\\\n'
            '\\hline\n'
            '\\end{tabular}\\\\\n'
            'Do đó $\\triangle AHB = \\triangle CKA$ (cạnh huyền - góc nhọn).\\\\\n'
            'Suy ra $AH = CK = %s\\text{ cm}$ và $AK = BH = %s\\text{ cm}$ (các cặp cạnh tương ứng).\\\\\n'
            'Vì điểm $A$ nằm giữa $H$ và $K$ nên $HK = AH + AK = %s + %s = %s\\text{ cm}$.'
            % (ck_str, bh_str, ck_str, bh_str, hk_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % hk_str
        
    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{\n' + str(loigiai) + '}\n'
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
