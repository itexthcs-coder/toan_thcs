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


def bt_dang19_p4_b5_c9_hh8(self):
    # Dạng 19: Thiết kế mái nhà chữ A (Thực tế)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bc = random.choice([9, 12, 15])
        ah_dec = Decimal('4.5')
        ak_dec = Decimal('1.5')
        mn = bc // 3
        ah_s = str(ah_dec).replace('.', ',')
        ak_s = str(ak_dec).replace('.', ',')

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (6,0);\n'
            '\\coordinate (A) at (3,2.7);\n'
            '\\coordinate (H) at (3,0);\n'
            '\\coordinate (M) at (2,1.8);\n'
            '\\coordinate (N) at (4,1.8);\n'
            '\\coordinate (K) at (3,1.8);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (M)--(N);\n'
            '\\draw[line width=1pt, dashed] (A)--(H);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (M) circle (1pt) node[above left] {$M$};\n'
            '\\fill (N) circle (1pt) node[above right] {$N$};\n'
            '\\fill (K) circle (1pt) node[below right] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Một khung mái nhà bằng thép có dạng tam giác cân $ABC$ với đáy $BC = %s\\text{ m}$ và chiều cao từ đỉnh nóc $A$ xuống thanh ngang đáy $BC$ là $AH = %s\\text{ m}$. '
            'Để tăng độ cứng cho mái, người thợ hàn thêm một thanh giằng ngang $MN$ song song với $BC$ ($M \\in AB, N \\in AC$) cắt $AH$ tại $K$ '
            'sao cho khoảng cách $AK = %s\\text{ m}$. Tính chiều dài thanh thép $MN$ cần cắt (bỏ qua độ dày mối hàn).\n%s'
            % (bc, ah_s, ak_s, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $MN // BC$ và $AH \\perp BC$ nên $AK \\perp MN$.\\\n'
            'Xét $\\Delta AMN$ và $\\Delta ABC$ có $MN // BC$ nên $\\widehat{AMN} = \\widehat{ABC}$ (đồng vị) và $\\widehat{ANM} = \\widehat{ACB}$ (đồng vị).\\\n'
            'Suy ra $\\Delta AMN \\backsim \\Delta ABC$ (góc - góc).\\\n'
            'Tương tự, $\\Delta AMK \\backsim \\Delta ABH$ (góc nhọn chung $\\widehat{BAH}$) nên $\\frac{AM}{AB} = \\frac{AK}{AH}$.\n'
            '\\item Từ các cặp tam giác đồng dạng trên, ta có:\\\n'
            '$\\frac{MN}{BC} = \\frac{AM}{AB} = \\frac{AK}{AH} \\Rightarrow MN = BC \\cdot \\frac{AK}{AH}$.\\\n'
            'Thay số: $MN = %s \\cdot \\frac{%s}{%s} = %s \\cdot \\frac{1}{3} = %s\\text{ m}$.\\\n'
            'Vậy chiều dài thanh thép $MN$ cần cắt là $%s\\text{ m}$.\n'
            '\\end{enumEX}'
            % (bc, ak_s, ah_s, bc, mn, mn)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
