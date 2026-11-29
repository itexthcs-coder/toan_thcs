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


def bt_dang17_p4_b5_c9_hh8(self):
    # Dạng 17: Tính chiều cao cây bằng gương phẳng (Thực tế)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        md_dec = random.choice([Decimal('1.2'), Decimal('1.4'), Decimal('1.5')])
        k_scale = random.choice([5, 6, 7])
        mc_dec = md_dec * k_scale
        ed_dec = random.choice([Decimal('1.5'), Decimal('1.6')])
        ac_dec = ed_dec * k_scale

        md_s = str(md_dec).replace('.', ',')
        mc_s = str(mc_dec).replace('.', ',')
        ed_s = str(ed_dec).replace('.', ',')
        ac_s = str(ac_dec).replace('.', ',')

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (C) at (0,0);\n'
            '\\coordinate (A) at (0,3.5);\n'
            '\\coordinate (M) at (3.5,0);\n'
            '\\coordinate (D) at (4.5,0);\n'
            '\\coordinate (E) at (4.5,1);\n'
            '\\draw[line width=1pt] (-0.5,0)--(5,0);\n'
            '\\draw[line width=1pt] (C)--(A) (D)--(E);\n'
            '\\draw[line width=1pt, dashed] (A)--(M)--(E);\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[above] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Bạn Minh muốn đo chiều cao $AC$ của một cây phượng trong sân trường bằng cách đặt một chiếc gương phẳng nằm ngửa trên mặt đất tại vị trí $M$ '
            'cách gốc cây $C$ một khoảng $MC = %s\\text{ m}$. Sau đó, Minh lùi dần ra xa gương theo phương $CM$ đến vị trí $D$ cách gương $MD = %s\\text{ m}$ '
            'thì nhìn thấy đỉnh ngọn cây $A$ hiện lên chính giữa tâm gương. Biết khoảng cách từ mắt bạn Minh ($E$) đến mặt đất là $ED = %s\\text{ m}$ '
            'và theo định luật phản xạ ánh sáng thì $\\widehat{AMC} = \\widehat{EMD}$. Tính chiều cao $AC$ của cây phượng.\n%s'
            % (mc_s, md_s, ed_s, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Coi thân cây $AC$ và người đứng $ED$ cùng vuông góc với mặt đất nên $\\widehat{ACM} = \\widehat{EDM} = 90^\\circ$.\\\n'
            'Xét hai tam giác vuông $\\Delta ACM$ và $\\Delta EDM$ có $\\widehat{AMC} = \\widehat{EMD}$ (giả thiết) nên $\\Delta ACM \\backsim \\Delta EDM$ (một cặp góc nhọn bằng nhau).\n'
            '\\item Từ hai tam giác đồng dạng trên, ta suy ra tỉ số cạnh tương ứng:\\\n'
            '$\\frac{AC}{ED} = \\frac{MC}{MD} \\Rightarrow AC = \\frac{ED \\cdot MC}{MD}$.\\\n'
            'Thay số: $AC = \\frac{%s \\cdot %s}{%s} = %s\\text{ m}$.\\\n'
            'Vậy chiều cao của cây phượng là $%s\\text{ m}$.\n'
            '\\end{enumEX}'
            % (ed_s, mc_s, md_s, ac_s, ac_s)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
