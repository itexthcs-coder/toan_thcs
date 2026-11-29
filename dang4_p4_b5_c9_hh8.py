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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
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


def bt_dang4_p4_b5_c9_hh8(self):
    # Dạng 4: Tam giác vuông kết hợp đường cao và điểm chia tỉ lệ trên cạnh huyền
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        scale_f = random.choice([1, 2])
        ab = 3 * scale_f
        ac = 4 * scale_f
        bc = 5 * scale_f
        bd = 2 * scale_f
        dc = 3 * scale_f
        de_str = latex(Rational(8 * scale_f, 5))
        df_str = latex(Rational(9 * scale_f, 5))
        ef_str = latex(sqrt(Rational(29 * scale_f * scale_f, 5)))

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,3);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (D) at ($(B)!0.4!(C)$);\n'
            '\\coordinate (E) at (0,1.8);\n'
            '\\coordinate (F) at (1.6,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (D)--(E) (D)--(F);\n'
            '\\draw[line width=1pt, dashed] (E)--(F);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (E) circle (1pt) node[left] {$E$};\n'
            '\\fill (F) circle (1pt) node[below] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. '
            'Trên cạnh $BC$ lấy điểm $D$ sao cho $BD = %s\\text{ cm}$. Kẻ $DE \\perp AB$ tại $E$ và $DF \\perp AC$ tại $F$.\\\n'
            'a) Chứng minh $\\Delta DBE \\backsim \\Delta FDC$.\\\n'
            'b) Tính độ dài đoạn thẳng $EF$.\n%s'
            % (ab, ac, bd, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Ta có $DE \\perp AB$ và $AC \\perp AB$ (vì $\\Delta ABC$ vuông tại $A$) nên $DE // AC$.\\\n'
            'Suy ra $\\widehat{EDB} = \\widehat{ACB}$ (hai góc đồng vị).\\\n'
            'Xét hai tam giác vuông $\\Delta DBE$ (vuông tại $E$) và $\\Delta FDC$ (vuông tại $F$) có: $\\widehat{EDB} = \\widehat{FCD}$ (chứng minh trên).\\\n'
            'Vậy $\\Delta DBE \\backsim \\Delta FDC$ (một cặp góc nhọn bằng nhau).\n'
            '\\item Áp dụng định lí Pythagore cho $\\Delta ABC$ vuông tại $A$, ta có: $BC = \\sqrt{AB^2 + AC^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$.\\\n'
            'Suy ra $DC = BC - BD = %s - %s = %s\\text{ cm}$.\\\n'
            'Xét $\\Delta DBE$ vuông tại $E$ và $\\Delta CBA$ vuông tại $A$ có góc $\\widehat{B}$ chung nên $\\Delta DBE \\backsim \\Delta CBA$.\\\n'
            'Do đó $\\frac{DE}{AC} = \\frac{BD}{BC} \\Rightarrow DE = \\frac{BD \\cdot AC}{BC} = \\frac{%s \\cdot %s}{%s} = %s\\text{ cm}$.\\\n'
            'Tương tự, $\\Delta FDC \\backsim \\Delta ABC$ nên $\\frac{DF}{AB} = \\frac{DC}{BC} \\Rightarrow DF = \\frac{DC \\cdot AB}{BC} = \\frac{%s \\cdot %s}{%s} = %s\\text{ cm}$.\\\n'
            'Xét $\\Delta DEF$ vuông tại $D$ (vì tứ giác $AEDF$ là hình chữ nhật nên $\\widehat{EDF} = 90^\\circ$), theo định lí Pythagore ta có:\\\n'
            '$EF = \\sqrt{DE^2 + DF^2} = \\sqrt{\\left(%s\\right)^2 + \\left(%s\\right)^2} = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
            % (
                ab, ac, bc,
                bc, bd, dc,
                bd, ac, bc, de_str,
                dc, ab, bc, df_str,
                de_str, df_str, ef_str
            )
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
