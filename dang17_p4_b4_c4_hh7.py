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

def bt_dang17_p4_b4_c4_hh7(self):
    # Dạng 17: Thực tế - Khung kèo mái nhà chữ A đối xứng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        hm = random.randint(120, 220)
        goc_a = random.choice([70, 80, 90])

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (6,0);\n'
            '\\coordinate (H) at (3,0);\n'
            '\\coordinate (A) at (3,3.5);\n'
            '\\coordinate (M) at (1.27,1.48);\n'
            '\\coordinate (N) at (4.73,1.48);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (A)--(H) (H)--(M) (H)--(N);\n'
            '\\draw[line width=1pt, dashed] (M)--(N);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (M) circle (1pt) node[above left] {$M$};\n'
            '\\fill (N) circle (1pt) node[above right] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Một khung kèo mái nhà có dạng tam giác $ABC$ cân tại $A$ với góc ở đỉnh $\\widehat{BAC} = %s^\\circ$, trong đó cột chống chính $AH$ được dựng vuông góc với xà ngang $BC$ tại $H$. '
            'Để gia cố thêm độ vững chắc, người thợ hàn hai thanh giằng phụ $HM$ và $HN$ lần lượt vuông góc với hai kèo mái $AB$ và $AC$ ($M \\in AB, N \\in AC$). Biết thanh giằng $HM$ dài $%s\\text{ cm}$.\\* '
            'a) Chứng minh hai tam giác vuông $\\Delta AHM$ và $\\Delta AHN$ bằng nhau, từ đó tính tổng chiều dài vật liệu làm hai thanh giằng $HM$ và $HN$.\\* '
            'b) Chứng minh đường thẳng nối hai chân thanh giằng $MN$ luôn song song với xà ngang $BC$.'
            '%s'
            % (goc_a, hm, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Bộ phận khung kèo} & \\textbf{Kí hiệu hình học} & \\textbf{Tính chất / Số đo} \\\\ \n'
            '\\hline\n'
            'Hai kèo mái chính & $AB, AC$ & $AB = AC$ (tam giác cân tại $A$) \\\\ \n'
            '\\hline\n'
            'Cột chống chính & $AH$ & $AH \\perp BC$ tại $H$ \\\\ \n'
            '\\hline\n'
            'Hai thanh giằng phụ & $HM, HN$ & $HM = HN = %s\\text{ cm}$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta AHB$ và $\\Delta AHC$ (cùng vuông tại $H$), có $AB = AC$ (vì $\\Delta ABC$ cân tại $A$) và $AH$ là cạnh chung.\\* '
            'Vậy $\\Delta AHB = \\Delta AHC$ (cạnh huyền -- cạnh góc vuông), suy ra $\\widehat{BAH} = \\widehat{CAH}$.\\* '
            'Xét hai tam giác vuông $\\Delta AHM$ (vuông tại $M$) và $\\Delta AHN$ (vuông tại $N$), có $AH$ là cạnh huyền chung và $\\widehat{MAH} = \\widehat{NAH}$.\\* '
            'Vậy $\\Delta AHM = \\Delta AHN$ (cạnh huyền -- góc nhọn), suy ra $HM = HN = %s\\text{ cm}$.\\* '
            'Tổng chiều dài vật liệu làm hai thanh giằng là: $HM + HN = %s + %s = %s\\text{ (cm)}$.\n'
            '\\item Từ $\\Delta AHM = \\Delta AHN$, suy ra $AM = AN$, nên $\\Delta AMN$ cân tại $A$.\\* '
            'Trong $\\Delta AMN$ cân tại $A$, ta có $\\widehat{AMN} = \\dfrac{180^\\circ - \\widehat{BAC}}{2}$.\\* '
            'Trong $\\Delta ABC$ cân tại $A$, ta cũng có $\\widehat{ABC} = \\dfrac{180^\\circ - \\widehat{BAC}}{2}$.\\* '
            'Suy ra $\\widehat{AMN} = \\widehat{ABC}$. Mà hai góc này ở vị trí đồng vị nên $MN // BC$.\n'
            '\\end{enumEX}'
            % (hm, hm, hm, hm, 2 * hm)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
